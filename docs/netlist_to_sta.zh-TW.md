# 從 netlist 到 slack：timing graph 與 STA 流程圖解

靜態時序分析（STA）要回答一個問題：**在最壞的情況下，每個訊號來得及在時脈週期內抵達嗎？**
它不模擬電路，而是把電路變成一張圖，再把圖掃過兩遍。

> **互動版：** 用瀏覽器開啟 [`netlist_to_sta.zh-TW.html`](netlist_to_sta.zh-TW.html)，可以播放、單步執行，也能改延遲和週期；另有 setup / hold 的波形動畫。
> GitHub 只會顯示它的原始碼，請先 clone 或下載再開；不需要網路。

本文用一個小電路走完整個流程，每一步都對應到專案裡的程式。圖由
`scripts/draw_sta_guide.py` 產生，數值與 `timing_graph_sta` 的輸出相同，最後一節有重現的指令。

## 1. 範例電路

`benchmarks/iscas/seq_example.bench`：四個閘、兩個正反器。`n3` 回授到 `q1`，`y` 回授到 `q2`。

![範例電路](figures/netlist_to_sta/circuit.svg)

```text
q1 = DFF(n3)        n1 = AND(a, q1)        n3 = NOT(n2)
q2 = DFF(y)         n2 = NOR(n1, b)        y  = XOR(n2, q2)
```

本文設定 AND 延遲 2、XOR 延遲 3、其他閘 1，時脈週期 5。

## 2. 把 netlist 抽象成 timing graph

每個**訊號**變成一個節點，每個**閘**變成從輸入到輸出的邊，邊上的數字是延遲。

![四條轉換規則](figures/netlist_to_sta/rules.svg)

| 電路 | timing graph | 原因 |
|---|---|---|
| 閘 | 每個輸入到輸出各一條邊，權重是閘的延遲 | 任何一個輸入變動都可能影響輸出 |
| 主要輸入 | 沒有進入邊的起點 | 訊號在時間 `a0` 抵達，預設 0 |
| 正反器 | `q` 當起點，另加終點 `q:d`，中間不連 | 資料在時脈邊緣才通過，前後屬於不同週期 |
| 主要輸出 | 另加終點 `訊號:po`，用延遲 0 的邊連過去 | 訊號同時推動其他閘時，仍要有自己的期限 |

轉換後得到 12 個節點、11 條邊。藍色是起點，紅框是終點：

![轉換後的 timing graph](figures/netlist_to_sta/graph.svg)

**兩件事被刻意丟掉：**

- **邏輯功能。** 圖裡看不出某個閘是 AND 還是 XOR，只剩延遲。因此 STA 不需要測試向量，但也會算到實際上不會發生的路徑（false path），結果偏保守。
- **回授。** 正反器切開後，`n3 → q1 → n1` 不再是迴圈。若切開後還有迴圈，就是組合邏輯迴圈，拓撲排序會回報錯誤。

程式：`parse_bench()`、`to_timing_graph()`（`src/graph/bench_netlist.cpp`）。

## 3. 整個流程

![整個流程](figures/netlist_to_sta/flow.svg)

### 圖怎麼存

`CsrGraph` 把所有邊壓進連續陣列。要找 `n2`（編號 5）推動誰，先查 `out_offsets[5]` 和 `out_offsets[6]`，得到 5 和 8，答案就在位置 5 到 7：

![CSR 陣列](figures/netlist_to_sta/csr.svg)

另有一組方向相反的 `in_offsets`、`in_src`、`in_delay`，算 arrival 時用來查「誰推動我」。

## 4. 決定計算順序

一個節點要等所有前級都算完才能算。Kahn 演算法從起點開始，每處理完一個節點，就把後級的「未完成前級數」減 1，減到 0 的排進佇列。
排完的節點比總數少，就表示有迴圈。

![Kahn 順序與分層](figures/netlist_to_sta/levels.svg)

「層」是從起點走來最多經過幾條邊。同一層的節點彼此沒有相依，可以同時算，這是平行化的基礎。單執行緒計算只需要順序，不需要分層。

## 5. 往前：arrival time

**最晚什麼時候到？** 取所有前級中最晚的：

```text
AT(起點) = a0
AT(v)    = max( AT(u) + 延遲(u→v) )      對所有前級 u
```

![arrival time 計算動畫](figures/netlist_to_sta/arrival_anim.svg)

圓點是各前級送來的候選值，節點取最大的；粗邊是決定結果的那條。（[靜態圖](figures/netlist_to_sta/arrival.svg)）

以 `y` 為例：經 `n2` 是 3 + 3 = 6，經 `q2` 是 0 + 3 = 3，取大的 6。

## 6. 往後：required time

**最晚什麼時候必須到？** 從終點往回，取所有後級中最嚴的：

```text
RT(終點) = r0（這裡是週期 5）
RT(v)    = min( RT(w) − 延遲(v→w) )      對所有後級 w
```

![required time 計算動畫](figures/netlist_to_sta/required_anim.svg)

方向相反：圓點從後級往回走，節點取最小的。（[靜態圖](figures/netlist_to_sta/required.svg)）

以 `n2` 為例：經 `y` 是 5 − 3 = 2，經 `n3` 是 5 − 1 = 4，經 `n2:po` 是 5 − 0 = 5，取小的 2。

## 7. 結論：slack 與關鍵路徑

```text
Slack(v) = RT(v) − AT(v)      負值 = 來不及
```

![slack 與關鍵路徑](figures/netlist_to_sta/slack.svg)

- **WNS**（最差的 slack）= −1。
- **TNS**（所有終點負 slack 的總和）= −2，來自 `y:po` 和 `q2:d`。
- **關鍵路徑**是 slack 最小的路徑：`a` 或 `q1` → `n1` → `n2` → `y`。這條路徑需要 6，但週期只有 5。
- `b`、`q2`、`n3` 都還有餘裕，加快它們沒有幫助。

arrival 和 required 各掃過每條邊一次，所以時間和「節點數加邊數」成正比，不必列舉所有路徑。

## 8. 改了一條邊之後：增量更新

改動很小時，不必全部重算。每算完一個節點，值有變才通知下一個。藍圈是 AT 有變的節點，紅圈是 RT 有變的節點。

**很快停下來**：`b → n2` 從 1 改成 2。`n2` 的 AT 仍由 `n1` 決定，往前立刻停止；往後只有 `b` 受影響。總共重算 2 次，完整計算要 24 次。

![增量更新：立刻停止](figures/netlist_to_sta/inc_stop.svg)

**傳得很遠**：`n2 → y` 從 3 改成 2。這條邊在關鍵路徑上，12 個節點有 8 個改變，重算 8 次。WNS 從 −1 變成 0，違規解決了。

![增量更新：傳開](figures/netlist_to_sta/inc_spread.svg)

所以增量更新快不快，主要看改動會傳多遠，而不只是改了幾條邊。程式：`IncrementalTimer`（`include/sta/incremental.hpp`）。

## 9. 逐層平行計算

![逐層平行](figures/netlist_to_sta/parallel.svg)

同一層分給多個執行緒，做完再一起進下一層。層太窄時大家都在等，所以又深又窄的圖不適合平行化。

此圖是示意：實際的 `LevelPool` 每份至少 256 個節點，這麼小的圖只會用一個執行緒。

## 10. 和真正的 STA 工具差在哪裡

本專案只保留圖的計算核心。OpenSTA 這類工具在同一個骨架上多了這些：

| 項目 | 本專案 | 真正的 STA |
|---|---|---|
| 閘延遲 | 固定數字，可依閘的種類和 fanout 設定 | 查 Liberty 表格，取決於輸入斜率和輸出負載 |
| 連線延遲 | 不另外計算 | 由寄生電阻電容計算 |
| 上升與下降 | 不分 | 分開計算 |
| 正反器 | clk-to-Q、setup、hold 都是 0 | 由元件庫提供 |
| 檢查 | 只有最晚抵達（類似 setup） | setup 用最晚值，hold 用最早值 |
| 時脈 | 一個理想時脈，所有終點共用週期 | 多個時脈、時脈樹延遲、skew |
| 例外 | 無 | false path、multicycle path（見[學習筆記](learning_notes.zh-TW.md#c-sdc限制條件怎麼影響-timing-graph)） |
| 製程與環境 | 一組數字 | 多個 corner 與 mode |

本專案的計算核心已和 OpenSTA 在相同的簡化條件下逐節點比對過，見 [opensta.md](opensta.md)。
接下來可以研究的機制整理在[學習筆記](learning_notes.zh-TW.md)。

## 11. 自己重現

```bash
cmake -S . -B build && cmake --build build -j
./build/timing_graph_sta benchmarks/iscas/seq_example.bench \
  --gate-delay AND=2 --gate-delay XOR=3 --period 5 --out result.csv
cat result.csv                          # 每個節點的 AT、RT、slack
python3 scripts/draw_sta_guide.py       # 重新產生本文的圖與互動版網頁
```
