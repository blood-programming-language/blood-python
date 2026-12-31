---
name: blood-python
description: "Blood C ABI interoperability with Python ctypes — inspect, test and integrate within stated limits."
---

# blood-python

Read the root README and SECURITY before integration.

```sh
blood build blood_python --emit cdylib --emit-header blood_python.h -o libblood_python.so && python3 -m unittest discover -v
```

Scope: One scalar addition API; Linux reference, no zero-copy arrays or published wheels.
