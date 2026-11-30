---
id: PTO-SCALAR-J
baseline_commit: a89a53d48f5708328be609fe2e6296ac8bdb4bc2
status: RECONCILED
---

## Decode

```asl
let offset = SignExtend{PTO_XLEN}(simm22);
```

## Operation

```asl
TPC = TPC + LSL(offset, 1);
```

## Internal reconciliation

<!-- NOT FOR MANUAL -->
- [Mnemonic owner](../../../asl/scalar/bru/J.asl) — canonical fields, applicable forms and accepted contract.
- [top-level.asl](../../../asl/scalar/model/dispatch/top-level.asl) — `ExecuteScalarInstructionCore`
- [bru.asl](../../../asl/scalar/model/dispatch/bru.asl) — `ExecuteDecodedBRUForm`, J case
- [semantics.asl](../../../asl/scalar/model/bru/semantics.asl) — `JumpRelative`

The signed 22-bit offset is in halfwords relative to the current TPC. Its XLEN sum supplies the successful continuation directly.
