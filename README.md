# blood-python — Blood C ABI scalar examples and installable Python ctypes wrapper

**Blood C ABI scalar examples and installable Python ctypes wrapper.** Independent community project maintained by [@CodesbyFebin](https://github.com/CodesbyFebin). Part of the [Blood Programming Language organization](https://github.com/blood-programming-language), not an official upstream project.

Status: experimental community project; Blood compiler 0.0.28. This v0.2.1 change is a review candidate until merged and CI passes.

## Verify

```sh
blood check && blood test && blood lint && blood build blood_python --emit cdylib -o libblood_python.so && python3 -m unittest discover -v
```

## Call Blood from Python

```sh
blood build blood_python --emit cdylib --emit-header blood_python.h -o libblood_python.so
python3 -c 'from bridge import BloodBridge; print(BloodBridge("./libblood_python.so").add_i32(3, 5))'
```

Expected output is 8. Arguments are validated as signed 32-bit integers. The wrapper also exposes `add_f64(1.5, 2.25)` and `utf8_byte_length("λ")`. Install the Python wrapper locally with `python3 -m pip install .`; build the shared library separately and pass its absolute path to `BloodBridge`. It is not a self-contained native wheel.

## When to use

| Question | Answer |
|---|---|
| What does this project do? | Blood C ABI scalar examples and installable Python ctypes wrapper. |
| Where is the implementation? | [lib.blood](lib.blood). |
| Is this production-ready? | No. Linux reference: i32 addition with widened result, f64 addition and UTF-8 byte length. Wrapper wheel requires a separately compiled native library. No PyPI release or zero-copy claim. |

## Reference

- [Agent instructions](skills/blood-python/SKILL.md)
- [Machine-readable index](llms.txt)
- [Security policy](SECURITY.md)
- [Upstream Blood](https://github.com/anomalyco/blood)
- [Support the maintainer](https://github.com/sponsors/CodesbyFebin)

MIT license; upstream vendored components keep their original notices.

## Related projects

- [Blood Programming Language community](https://github.com/blood-programming-language)
- [Documentation](https://blood-programming-language.github.io/libraries-blood-python.html)
- [blood-mcp](https://github.com/blood-programming-language/blood-mcp)
- [blood-sandbox](https://github.com/blood-programming-language/blood-sandbox)

## Blood toolchain

Manifest: [package.blood](package.blood). Check with Blood 0.0.28: `blood check && blood test && blood lint`. The pinned shared CI also checks the build.
