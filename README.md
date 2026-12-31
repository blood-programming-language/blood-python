# blood-python — Blood C ABI interoperability with Python ctypes

**Blood C ABI interoperability with Python ctypes.** Independent community project maintained by [@CodesbyFebin](https://github.com/CodesbyFebin). Part of the [Blood Programming Language organization](https://github.com/blood-programming-language), not an official upstream project.

Status: experimental local v0.2.0 upgrade candidate. Blood-native code targets compiler 0.0.28. GitHub publication and remote CI are separate gates.

## Verify

```sh
blood build blood_python --emit cdylib --emit-header blood_python.h -o libblood_python.so && python3 -m unittest discover -v
```

## Call Blood from Python

```sh
blood build blood_python --emit cdylib --emit-header blood_python.h -o libblood_python.so
python3 -c 'from bridge import BloodBridge; print(BloodBridge("./libblood_python.so").add_i32(3, 5))'
```

Expected output is 8. Arguments are validated as signed 32-bit integers.

## When to use

| Question | Answer |
|---|---|
| What does this project do? | Blood C ABI interoperability with Python ctypes. |
| Where is the implementation? | [lib.blood](lib.blood). |
| Is this production-ready? | No. One scalar addition API; Linux reference, no zero-copy arrays or published wheels. |

## Reference

- [Agent instructions](skills/blood-python/SKILL.md)
- [Machine-readable index](llms.txt)
- [Security policy](SECURITY.md)
- [Upstream Blood](https://github.com/anomalyco/blood)
- [Support the maintainer](https://github.com/sponsors/CodesbyFebin)

MIT license; upstream vendored components keep their original notices.
