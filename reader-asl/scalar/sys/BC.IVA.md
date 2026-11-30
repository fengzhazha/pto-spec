---
id: PTO-SCALAR-BC-IVA
baseline_commit: a89a53d48f5708328be609fe2e6296ac8bdb4bc2
status: RECONCILED
---

## Decode

```asl
let n = UInt(SrcL);
```

## Operation

```asl
let operand = Reg5[n];

BundleCacheEpoch = BundleCacheEpoch + 1;
RecordMaintenance(Maintenance_BC_IVA, operand);
```

## Internal reconciliation

<!-- NOT FOR MANUAL -->
- [Mnemonic owner](../../../asl/scalar/sys/BC.IVA.asl) — accepted fields, placement, effects and catalog form `bc_iva_32_c166de534c98`.
- [generate-asl-decoders](../../../scripts/generate-asl-decoders) — `DecodeScalarForm`, `DecodeScalarOperandRaw`, `ScalarFormOperandsLegal`, and `ScalarRegisterOperandsLegal`.
- [top-level.asl](../../../asl/scalar/model/dispatch/top-level.asl) — `ExecuteScalarInstructionCore`.
- [sys.asl](../../../asl/scalar/model/dispatch/sys.asl) — `ExecuteDecodedSYSForm`.
- [semantics.asl](../../../asl/scalar/model/sys/semantics.asl) — `MaintenanceAccessPermitted`, `ExecuteMaintenance` and, for virtual-address TLB forms, `IsCanonicalAddress48`.
- [execution-context.asl](../../../asl/arch/programming-model/execution-context.asl) — `PTO-STATE-ARCH-MAINTENANCE`.
- [scalar-decode-bc-iva-canonical-001](../../../tests/asl/scalar/sys/BC.IVA/scalar-decode-bc-iva-canonical-001.asl)
- [scalar-exec-bc-iva-direct-001](../../../tests/asl/scalar/sys/BC.IVA/scalar-exec-bc-iva-direct-001.asl)

Common scalar placement requires an active SYS body, entered after form decode. Placement and source readiness are checked before the shown effects. Success advances TPC by 4 bytes.

The scope is the supplied bundle-cache virtual-address scope token. All ACRs can issue this local synchronous hint. The model exposes completion through exactly one epoch increment and the original operation/operand record. This path performs no ordinary load, store, or architectural cache-line data update.
