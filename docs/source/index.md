# ASV Runner

Welcome to ASV Runner, the pure Python core of [ASV (Airspeed-Velocity)](https://asv.readthedocs.io/). ASV
Runner provides essential functionality for benchmarking Python packages with
ease and efficiency.

Key Features:
- **Benchmark Classes**: ASV Runner includes the core benchmark classes for
  `asv` that enable accurate measurement of performance metrics such as runtime,
  memory consumption, and peak memory usage.
- **Minimal Dependencies**: ASV Runner has minimal dependencies, relying
  primarily on pure Python for timing operations.
- **Flexible Integration**: ASV Runner is a core component of  ASV, enabling
  comprehensive benchmarking of Python packages throughout their development
  lifecycle.

ASV runner is a powerful framework for leveraging `asv`'s rich plugin ecosystem.
Explore the documentation and discover how ASV Runner can help you accurately
measure and analyze the performance of your Python packages.

```{toctree}
:maxdepth: 2
:caption: Contents

apidocs/index
bplugin-list
development/benchmark_plugins
CHANGELOG
```

## Reusing setup in timing benchmarks

Timing benchmarks run setup and teardown for each timed call by default
(`setup_scope = "call"`). For a benchmark whose timed calls leave the
prepared state reusable, set `setup_scope = "sample"` on its function,
class, or module:

```python
class Suite:
    setup_scope = "sample"
    number = 100

    def setup(self):
        self.values = tuple(range(1000))

    def time_sum(self):
        sum(self.values)
```

This runs setup once for each sample, times all calls in the sample, then
runs teardown. Warmup and automatic calibration use the same scope. Setup
and teardown are excluded from the reported time.

## Indices and tables

- [](genindex)
- [](modindex)
- [](search)

- [CI and release notes](development/release.md)
