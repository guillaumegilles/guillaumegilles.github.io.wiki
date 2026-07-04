---
title: "UEFI"
---

**E**xtensible **F**irmware **I**nterface est une interface de _bootstrapping_
visant à remplacer BIOS.

## Secure Boot
### Has the system booted via Secure Boot?

```shell
sudo mokutil --sb-state
```

Returns SecureBoot enabled,

## MOK - Machine Owner Key
There are extra keys that can be managed by the user, called machine owner key, or MOK.
