### Description

This enum defines contexts from which a tool palette context menu might be launched.

### Visual Basic

```
Public Enum ContextMenuMode
  ContextMenuEditorImage = 1
  ContextMenuPaletteBackground = 2
  ContextMenuPaletteSetCaption = 4
  ContextMenuPaletteSetOptionButton = 5
  ContextMenuPaletteSetTab = 3
  ContextMenuPaletteTool = 0
  ContextNone = -1
End Enum
```

### C#

```
public enum ContextMenuMode {
  ContextMenuEditorImage = 1,
  ContextMenuPaletteBackground = 2,
  ContextMenuPaletteSetCaption = 4,
  ContextMenuPaletteSetOptionButton = 5,
  ContextMenuPaletteSetTab = 3,
  ContextMenuPaletteTool = 0,
  ContextNone = -1
}
```

### Members

| Members | Description |
| --- | --- |
| ContextMenuEditorImage = 1 | Editor image mode. |
| ContextMenuPaletteBackground = 2 | Palette background mode. |
| ContextMenuPaletteSetCaption = 4 | Palette set caption mode. |
| ContextMenuPaletteSetOptionButton = 5 | Palette set option button mode. |
| ContextMenuPaletteSetTab = 3 | Palette set tab mode. |
| ContextMenuPaletteTool = 0 | Palette tool mode. |
| ContextNone = -1 | No context mode. |
