---
id: PTO-SCALAR-FENCE-D
baseline_commit: a89a53d48f5708328be609fe2e6296ac8bdb4bc2
status: RECONCILED
---

## Decode

```asl
let predecessor = PRED_IMM;
let successor = SUCC_IMM;
```

## Operation

```asl
ReservationValid = FALSE;
LastFencePredecessor = predecessor;
LastFenceSuccessor = successor;
if predecessor[3] == '1' || successor[3] == '1' then
    InstructionCacheEpoch = InstructionCacheEpoch + 1;
end;
RecordDataFence(predecessor, successor);
```

## Internal reconciliation

<!-- NOT FOR MANUAL -->
- [Mnemonic owner](../../../asl/scalar/sys/FENCE.D.asl) — accepted fields, placement, effects and catalog form `fence_d_32_f4783f17d84d`.
- [generate-asl-decoders](../../../scripts/generate-asl-decoders) — `DecodeScalarForm`, `DecodeScalarOperandRaw`, `ScalarFormOperandsLegal`, and `ScalarRegisterOperandsLegal`.
- [top-level.asl](../../../asl/scalar/model/dispatch/top-level.asl) — `ExecuteScalarInstructionCore`.
- [sys.asl](../../../asl/scalar/model/dispatch/sys.asl) — `ExecuteDecodedSYSForm`.
- [semantics.asl](../../../asl/scalar/model/sys/semantics.asl) — `FenceData`.
- [memory-events.asl](../../../asl/arch/memory-model/memory-events.asl) — fence event mask classification.
- [atomicity.asl](../../../asl/arch/memory-model/atomicity.asl) — `RecordDataFenceEvent`.
- [scalar-decode-fence-d-canonical-001](../../../tests/asl/scalar/sys/FENCE.D/scalar-decode-fence-d-canonical-001.asl)
- [scalar-exec-fence-d-direct-001](../../../tests/asl/scalar/sys/FENCE.D/scalar-exec-fence-d-direct-001.asl)
- [scalar-order-fence-d-mask-matrix-001](../../../tests/asl/scalar/sys/FENCE.D/scalar-order-fence-d-mask-matrix-001.asl)

Common scalar placement requires an active SYS body, entered after form decode. Placement and source readiness are checked before the shown effects. Success advances TPC by 4 bytes.

Each 4-bit mask selects data reads, data writes, device accesses and instruction visibility in bits 0 through 3. The model retains both masks exactly, including zero. Bit 3 in either mask advances the instruction-cache epoch once. The data-fence ordering event follows these effects when memory-event capture is enabled. FENCE.D itself performs no ordinary data access.
