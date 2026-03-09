### Description

This .NET enum wraps the `AcGsDevice.RendererType` ObjectARX enum. This enum's values control a renderer type set by an `Device`.

### Visual Basic

```
Public Enum RendererType
  Default
  Software
  SoftwareNewViewsOnly
  FullRender
  SelectionRender
End Enum
```

### C#

```
public enum RendererType {
  Default,
  Software,
  SoftwareNewViewsOnly,
  FullRender,
  SelectionRender
}
```

### Members

| Members | Description |
| --- | --- |
| Default | The default rendering stack configuration. |
| Software | Uses software acceleration regardless of the settings in the GS configuration. |
| SoftwareNewViewsOnly | Uses software acceleration regardless of the settings in the GS configuration for new views only. |
| FullRender | The high-end renderer (mental ray) will be used for rendering. |
| SelectionRender | Rendering by selection. |
