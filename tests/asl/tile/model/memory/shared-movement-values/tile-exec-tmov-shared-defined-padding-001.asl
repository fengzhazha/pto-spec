// PTO-TEST: {"id":"PTO-AVS-TILE-TMOV-SHARED-DEFINED-PADDING-001","source":"asl/tile/model/memory/shared-movement-values.asl","requirements":["PTO-TMOV-CONTRACT-001"],"kind":"execution","summary":"NORM Shared extraction preserves padding and selected valid-region definedness","pass_condition":"A defined padding value and an undefined padding slot retain their state, and a PE0-only fully defined valid rectangle yields a fully defined result","related_sources":["asl/tile/layout-and-rearrangement/layout/TMOV.asl","asl/tile/model/definedness/elements.asl"]}
func main() => integer
begin
    ResetProfileState();
    ConfigureTile(0, 512, 4, 16, 1, 2, TileDataType_U64, TileLayout_RowMajor);
    ConfigureTile(1, 512, 4, 16, 1, 2, TileDataType_U64, TileLayout_RowMajor);
    var source = _Tiles[[0]];
    source = TileInfoWithLogicalElementAndDefined(source, 0, Zeros{PTO_XLEN} + 1, TRUE);
    source = TileInfoWithLogicalElementAndDefined(source, 1, Zeros{PTO_XLEN} + 2, TRUE);
    source = TileInfoWithLogicalElementAndDefined(source, 2, Zeros{PTO_XLEN} + 99, TRUE);
    source = TileInfoWithLogicalElementAndDefined(source, 3, Zeros{PTO_XLEN} + 77, FALSE);
    let target = TileOutputValueTarget { destination = 1, value = _Tiles[[1]] };
    let result = TMOVSharedToLocalToValue(target, Zeros{6} as SharedTileID, source, '1000');
    assert result.contents_defined && result.defined_valid_elements == 2;
    assert TileLogicalElementDefined(result, 2) && TileReadLogicalElement(result, 2) == Zeros{PTO_XLEN} + 99;
    assert !TileLogicalElementDefined(result, 3);
    var sources: CorePETileInfos;
    sources[[0 as MemoryAgentId]] = source;
    let selected = TMOVSharedToLocalPerPEToValue(target, sources, '1000');
    assert selected.contents_defined && selected.defined_valid_elements == 2;
    assert TileLogicalElementDefined(selected, 2) && TileReadLogicalElement(selected, 2) == Zeros{PTO_XLEN} + 99;
    assert !TileLogicalElementDefined(selected, 3);
    return 0;
end;
