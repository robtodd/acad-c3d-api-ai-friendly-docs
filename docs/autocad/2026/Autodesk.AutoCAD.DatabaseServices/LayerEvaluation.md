### Description

This .NET enum wraps the ObjectARX `AcDb::LayerEvaluation` enumeration.

This enum supports the new API exposure of the LAYEREVAL header variable.

### C#

```
public enum LayerEvaluation {
  NoNewLayerEvaluation,
  EvalNewXrefLayers,
  EvalAllNewLayers
}
```

### Visual Basic

```
Public Enum LayerEvaluation
  NoNewLayerEvaluation
  EvalNewXrefLayers
  EvalAllNewLayers
End Enum
```

### Members

| Members | Description |
| --- | --- |
| NoNewLayerEvaluation | New layer creation is not tracked |
| EvalNewXrefLayers | Track new xref layers only |
| EvalAllNewLayers | Track new layer creation in the current drawing and attached xrefs |
