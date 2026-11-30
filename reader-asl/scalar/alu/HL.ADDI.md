---
id: PTO-SCALAR-HL-ADDI
baseline_commit: a89a53d48f5708328be609fe2e6296ac8bdb4bc2
status: RECONCILED
---

## Decode

```asl
let d = UInt(RegDst);
let n = UInt(SrcL);
let immediate = ZeroExtend{PTO_XLEN}(uimm24);
```

## Operation

```asl
let left = Reg5[n];

let result : bits(PTO_XLEN) = left + immediate;
Reg5[d] = result;
```

## Internal reconciliation

<!-- NOT FOR MANUAL -->
- [Mnemonic owner](../../../asl/scalar/alu/HL.ADDI.asl) — fields, defaults, applicability and accepted contract.
- [Scalar form catalog](../../../spec/catalog/scalar-forms.json) — `hl_addi_48_9d3818bfbe64`
- [top-level.asl](../../../asl/scalar/model/dispatch/top-level.asl) — `ExecuteScalarInstructionCore`
- [Generated decode](../../../scripts/generate-asl-decoders) — `DecodeScalarForm`, `ScalarOperationOfForm`, `DecodeScalarOperandRaw`
- [alu.asl](../../../asl/scalar/model/dispatch/alu.asl) — `ExecuteDecodedALUForm → ExecuteDecodedImmediateBinary`
- [decode.asl](../../../asl/scalar/model/dispatch/decode.asl) — `ScalarDecodedWord`
- [semantics.asl](../../../asl/scalar/model/alu/semantics.asl) — `ScalarBinary`

Decode zero-extends the reassembled 24-bit immediate. The source is read before the
destination effect. The result is fixed-width XLEN. The shared Scalar boundary covers
decoding, applicability, operand readiness and sequential retirement.
