---
id: PTO-BLOCK-B-HINT
baseline_commit: a89a53d48f5708328be609fe2e6296ac8bdb4bc2
status: RECONCILED
---

## Decode

```asl
// Ordinary form carries V, L/UL, temp and prefetch_size.
// TRACE form carries only B/E.
let trace = FieldPresent(B/E);
let trace_end = if trace then B/E == '1' else FALSE;
let valid = if trace then FALSE else V == '1';
let likely = if trace then FALSE else L/UL == '1';
let temperature = if trace then Zeros{2} else temp;
let lines = if trace then Zeros{12} else prefetch_size;
let payload = EncodedInstruction;
```

## Operation

```asl
if trace then
    let start = TPC;
    let next = start + 4;
    if Block.active then
        if !CommitBlock(start) then return; end;
        if TPC != start then return; end;
    end;
    OpenBlock(start, Standard, Fallthrough, next, next, next, TRUE, NoDescriptor);
elsif !Block.in_header || Hint.present then
    RaiseTrap(Fault_BundleControl, TPC);
    return;
end;

Hint.payload = payload;
Hint.present = TRUE;
Hint.trace = trace;
Hint.trace_end = trace_end;
Hint.branch_valid = valid;
Hint.branch_likely = likely;
Hint.temperature = temperature;
Hint.prefetch_size = lines;
Hint.epoch = Hint.epoch + 1;
```

## Internal reconciliation

<!-- NOT FOR MANUAL -->
- [Mnemonic owner](../../../asl/block/lifecycle/B.HINT.asl) — canonical forms, operand fields and accepted contract.
- [top-level.asl](../../../asl/arch/dispatch/top-level.asl) — ExecutePTOInstruction
- [top-level.asl](../../../asl/block/model/dispatch/top-level.asl) — ExecuteCommandInstruction and CommandFormOperandsLegal
- [commands.asl](../../../asl/block/model/dispatch/commands.asl) — ExecuteDecodedBundleCommand
- [validation.asl](../../../asl/block/model/commit/validation.asl) — LinxTraceBoundaryHintApplies, CompleteBundleAt
- [begin.asl](../../../asl/block/model/lifecycle/begin.asl) — BeginBundle
- [semantics.asl](../../../asl/scalar/model/sys/semantics.asl) — BundleTransformHint

Ordinary form latches one advisory record and uses shared four-byte retirement. TRACE first completes a predecessor and opens a new Standard block only on the selected path. BeginBundle advances TRACE to its next header PC. The opened block stays live with no installed operation descriptor. The pinned LinxTraceBoundaryHintApplies predicate is always false. Field spellings B/E and L/UL are catalog names; ASL decoder symbols are B_E and L_UL. The epoch increments for both forms.
