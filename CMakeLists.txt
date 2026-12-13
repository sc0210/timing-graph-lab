cmake_minimum_required(VERSION 3.20)
project(timing_graph_lab LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)
if(NOT CMAKE_BUILD_TYPE)
  set(CMAKE_BUILD_TYPE Release CACHE STRING "Build type" FORCE)
endif()

set(TGL_SANITIZER "" CACHE STRING "Sanitizer build: '' | address (ASan+UBSan) | thread (TSan)")
option(TGL_FUZZ "Build libFuzzer targets (Clang only; implies ASan + UBSan)" OFF)
option(TGL_NATIVE "Compile with -march=native (results become CPU-specific)" OFF)
set(TGL_TBB AUTO CACHE STRING
    "oneTBB engines (level_parallel_tbb, dag_parallel_tbb): AUTO | ON | BUNDLED | OFF")
set_property(CACHE TGL_TBB PROPERTY STRINGS AUTO ON BUNDLED OFF)
find_package(Threads REQUIRED)

add_compile_options(-Wall -Wextra -Wpedantic -Wno-missing-field-initializers)
# No fused multiply-add contraction: Clang contracts a*b+c by default on arm64 (Apple
# Silicon), which changes rounding and breaks bit-identical results across platforms.
add_compile_options(-ffp-contract=off)
if(TGL_NATIVE)
  add_compile_options(-march=native)
endif()
if(TGL_SANITIZER STREQUAL "address")
  add_compile_options(-fsanitize=address,undefined -fno-omit-frame-pointer -fno-sanitize-recover=all)
  add_link_options(-fsanitize=address,undefined)
elseif(TGL_SANITIZER STREQUAL "thread")
  add_compile_options(-fsanitize=thread -fno-omit-frame-pointer)
  add_link_options(-fsanitize=thread)
elseif(NOT TGL_SANITIZER STREQUAL "")
  message(FATAL_ERROR "TGL_SANITIZER must be '', address or thread")
endif()
if(TGL_FUZZ)
  if(NOT CMAKE_CXX_COMPILER_ID MATCHES "Clang")
    message(FATAL_ERROR "TGL_FUZZ needs Clang (libFuzzer)")
  endif()
  if(TGL_SANITIZER STREQUAL "thread")
    message(FATAL_ERROR "TGL_FUZZ cannot be combined with TGL_SANITIZER=thread")
  endif()
  # Coverage instrumentation for all code; the fuzzer runtime is linked into fuzz targets only.
  add_compile_options(-fsanitize=fuzzer-no-link,address,undefined -fno-omit-frame-pointer -fno-sanitize-recover=all)
  add_link_options(-fsanitize=address,undefined)
endif()

# oneTBB, after the compile options above so that a bundled build inherits the sanitizer.
#   AUTO    system TBB, else the third_party/oneTBB submodule if checked out, else none.
#           Under TSan the submodule is preferred: a prebuilt libtbb is not instrumented and
#           TSan reports false races inside TBB's task allocator.
#   ON      like AUTO, but an error if neither is available
#   BUNDLED always build the submodule
set(TGL_TBB_BUNDLED_DIR ${CMAKE_CURRENT_SOURCE_DIR}/third_party/oneTBB)
set(TGL_HAVE_TBB OFF)
set(TGL_TBB_SOURCE none)
set(_tgl_tbb_bundle_ok OFF)
if(EXISTS ${TGL_TBB_BUNDLED_DIR}/CMakeLists.txt)
  set(_tgl_tbb_bundle_ok ON)
endif()
if(NOT TGL_TBB MATCHES "^(AUTO|ON|BUNDLED|OFF)$")
  message(FATAL_ERROR "TGL_TBB must be AUTO, ON, BUNDLED or OFF")
elseif(TGL_TBB STREQUAL "BUNDLED")
  if(NOT _tgl_tbb_bundle_ok)
    message(FATAL_ERROR "TGL_TBB=BUNDLED: run git submodule update --init third_party/oneTBB")
  endif()
  set(TGL_TBB_SOURCE bundled)
elseif(NOT TGL_TBB STREQUAL "OFF")
  if(TGL_SANITIZER STREQUAL "thread" AND _tgl_tbb_bundle_ok)
    set(TGL_TBB_SOURCE bundled)
  elseif(NOT TGL_SANITIZER STREQUAL "thread" OR TGL_TBB STREQUAL "ON")
    find_package(TBB QUIET)
    if(TBB_FOUND)
      set(TGL_TBB_SOURCE system)
    elseif(_tgl_tbb_bundle_ok)
      set(TGL_TBB_SOURCE bundled)
    endif()
  else()
    message(STATUS "TGL_TBB=AUTO under TSan needs the submodule (a prebuilt libtbb is not instrumented)")
  endif()
  if(TGL_TBB STREQUAL "ON" AND TGL_TBB_SOURCE STREQUAL "none")
    message(FATAL_ERROR "TGL_TBB=ON: install oneTBB or run git submodule update --init third_party/oneTBB")
  endif()
endif()

if(TGL_TBB_SOURCE STREQUAL "bundled")
  set(TBB_TEST OFF CACHE BOOL "" FORCE)
  set(TBB_EXAMPLES OFF CACHE BOOL "" FORCE)
  set(TBB_STRICT OFF CACHE BOOL "" FORCE)
  set(TBB_INSTALL OFF CACHE BOOL "" FORCE)
  set(TBBMALLOC_BUILD OFF CACHE BOOL "" FORCE)
  set(TBBMALLOC_PROXY_BUILD OFF CACHE BOOL "" FORCE)
  set(TBB_DISABLE_HWLOC_AUTOMATIC_SEARCH ON CACHE BOOL "" FORCE)  # tbbbind (NUMA pinning) is not used
  set(TBB_OUTPUT_DIR_BASE third_party/oneTBB/lib)
  add_subdirectory(${TGL_TBB_BUNDLED_DIR} ${CMAKE_BINARY_DIR}/third_party/oneTBB EXCLUDE_FROM_ALL)
  # Third-party code: its warnings are not ours to fix, and its headers count as system headers.
  set_target_properties(tbb PROPERTIES COMPILE_WARNING_AS_ERROR OFF)
  get_target_property(_tgl_tbb_inc tbb INTERFACE_INCLUDE_DIRECTORIES)
  set_target_properties(tbb PROPERTIES INTERFACE_SYSTEM_INCLUDE_DIRECTORIES "${_tgl_tbb_inc}")
  file(STRINGS ${TGL_TBB_BUNDLED_DIR}/include/oneapi/tbb/version.h _tgl_tbb_ver REGEX "#define TBB_VERSION_(MAJOR|MINOR) ")
  string(REGEX REPLACE "[^0-9;]" "" _tgl_tbb_ver "${_tgl_tbb_ver}")
  string(REPLACE ";" "." TBB_VERSION "${_tgl_tbb_ver}")
endif()
if(NOT TGL_TBB_SOURCE STREQUAL "none")
  set(TGL_HAVE_TBB ON)
  message(STATUS "oneTBB ${TBB_VERSION} (${TGL_TBB_SOURCE}): TBB engines enabled")
else()
  message(STATUS "oneTBB not used: TBB engines disabled")
endif()
set(TGL_HAVE_TBB ${TGL_HAVE_TBB} CACHE INTERNAL "TBB engines compiled in (read by run_suite.py)")
set(TGL_TBB_SOURCE ${TGL_TBB_SOURCE} CACHE INTERNAL "system | bundled | none (read by run_suite.py)")

add_library(tgl
  src/graph/edge_list.cpp
  src/graph/csr_graph.cpp
  src/graph/generators.cpp
  src/graph/bench_netlist.cpp
  src/sta/incremental.cpp
  src/sta/trace.cpp)
target_include_directories(tgl PUBLIC include)
target_link_libraries(tgl PUBLIC Threads::Threads)
if(TGL_HAVE_TBB)
  target_link_libraries(tgl PUBLIC TBB::tbb)
  target_compile_definitions(tgl PUBLIC TGL_HAVE_TBB=1)
endif()

add_executable(timing_graph_sta src/tools/timing_graph_sta.cpp)
target_link_libraries(timing_graph_sta PRIVATE tgl)
add_executable(timing_graph_trace src/tools/timing_graph_trace.cpp)
target_link_libraries(timing_graph_trace PRIVATE tgl)

add_executable(timing_graph_bench src/benchmark/timing_graph_bench.cpp)
target_link_libraries(timing_graph_bench PRIVATE tgl)
string(TOUPPER "${CMAKE_BUILD_TYPE}" _bt)
target_compile_definitions(timing_graph_bench PRIVATE
  TGL_BUILD_TYPE="${CMAKE_BUILD_TYPE}"
  TGL_CXX_FLAGS="${CMAKE_CXX_FLAGS} ${CMAKE_CXX_FLAGS_${_bt}}")

enable_testing()
foreach(suite unit property differential regression stress trace netlist)
  add_executable(test_${suite} tests/${suite}/test_${suite}.cpp)
  target_link_libraries(test_${suite} PRIVATE tgl)
  add_test(NAME ${suite} COMMAND test_${suite})
  set_tests_properties(${suite} PROPERTIES LABELS ${suite})
endforeach()
target_compile_definitions(test_trace PRIVATE TGL_TRACE_DIR="${CMAKE_CURRENT_SOURCE_DIR}/tests/traces")
target_compile_definitions(test_netlist PRIVATE TGL_BENCH_DIR="${CMAKE_CURRENT_SOURCE_DIR}/benchmarks/iscas")

add_test(NAME bench_smoke
  COMMAND timing_graph_bench --topology reconvergent --nodes 3000 --layers 30 --repetitions 1 --warmup 0
          --threads 1,2 --representation list,csr,csr_level --barrier spin,block,spin_merged,block_merged
          --inc-mode conservative,early_stop,level_buckets,parallel_buckets --output ${CMAKE_BINARY_DIR}/bench_smoke.csv)
set_tests_properties(bench_smoke PROPERTIES LABELS integration)
# Fuzz targets. Each is always built as <target>_replay (corpus + deterministic random
# inputs, a regular test on every compiler); TGL_FUZZ=ON also builds the libFuzzer binary.
foreach(target edge_list_reader engine bench_parser)
  add_executable(fuzz_${target}_replay fuzz/fuzz_${target}.cpp fuzz/standalone_driver.cpp)
  target_link_libraries(fuzz_${target}_replay PRIVATE tgl)
  if(TGL_FUZZ)
    add_executable(fuzz_${target} fuzz/fuzz_${target}.cpp)
    target_link_libraries(fuzz_${target} PRIVATE tgl)
    target_link_options(fuzz_${target} PRIVATE -fsanitize=fuzzer)
  endif()
endforeach()
add_test(NAME fuzz_edge_list_reader_replay
  COMMAND fuzz_edge_list_reader_replay ${CMAKE_CURRENT_SOURCE_DIR}/fuzz/corpus/edge_list_reader)
add_test(NAME fuzz_engine_replay
  COMMAND fuzz_engine_replay --random 3000 ${CMAKE_CURRENT_SOURCE_DIR}/fuzz/corpus/engine)
add_test(NAME fuzz_bench_parser_replay
  COMMAND fuzz_bench_parser_replay ${CMAKE_CURRENT_SOURCE_DIR}/fuzz/corpus/bench_parser)
set_tests_properties(fuzz_edge_list_reader_replay fuzz_engine_replay fuzz_bench_parser_replay PROPERTIES LABELS fuzz)

add_test(NAME trace_cli COMMAND timing_graph_trace ${CMAKE_CURRENT_SOURCE_DIR}/tests/traces/plan_example.trace)
set_tests_properties(trace_cli PROPERTIES LABELS integration)
add_test(NAME sta_cli_c17 COMMAND timing_graph_sta ${CMAKE_CURRENT_SOURCE_DIR}/benchmarks/iscas/c17.bench)
set_tests_properties(sta_cli_c17 PROPERTIES LABELS integration PASS_REGULAR_EXPRESSION "max arrival 3, WNS 0")
if(TGL_HAVE_TBB)
  add_test(NAME bench_smoke_tbb
    COMMAND timing_graph_bench --topology reconvergent --nodes 3000 --layers 30 --repetitions 1 --warmup 0
            --algorithm parallel --threads 1,2 --barrier tbb,tbb_dag --output ${CMAKE_BINARY_DIR}/bench_smoke_tbb.csv)
  set_tests_properties(bench_smoke_tbb PROPERTIES LABELS integration)
endif()
