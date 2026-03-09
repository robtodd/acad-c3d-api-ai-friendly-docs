### Description

This .NET class wraps the `AcGiVisualStyle::Type` ObjectARX class.

Describes the type of Visual Style that is in effect.

### Visual Basic

```
Public Enum VisualStyleType
  Basic = 7
  Brighten = 12
  ColorChange = &H10
  Conceptual = 9
  Custom = 10
  Dim = 11
  DisplayOnly = &H13
  EdgeColorOff = &H16
  EdgeOnly = &H12
  EmptyStyle = &H1f
  FaceOnly = &H11
  FacePattern = 15
  Flat = 0
  FlatWithEdges = 1
  Gouraud = 2
  GouraudWithEdges = 3
  Hidden = 6
  JitterOff = 20
  LinePattern = 14
  OverhangOff = &H15
  Realistic = 8
  Shaded = &H1b
  ShadedWithEdges = &H1a
  ShadesOfGray = &H17
  Sketchy = &H18
  Thicken = 13
  Wireframe2D = 4
  Wireframe3D = 5
  XRay = &H19
End Enum
```

### Members

| Members | Description |
| --- | --- |
| Basic = 7 | Basic default visual style. |
| Brighten = 12 | Visual style used for a brightening effect. |
| ColorChange = 0x10 | Visual style used to apply a change of color. |
| Conceptual = 9 | Conceptual visual style. |
| Custom = 10 | Custom, user defined visual visual style. |
| Dim = 11 | Visual style used for a dimming effect. |
| DisplayOnly = 0x13 | Display properties only visual style. All non-display properties are set to inherit. |
| EdgeColorOff = 0x16 | Edge style override visual style with edge color off. All other properties are set to inherit. |
| EdgeOnly = 0x12 | Edge properties only visual style. All non-edge properties are set to inherit. |
| EmptyStyle = 0x1f | Visual style with all properties set to inherit. This effectively creates an empty style upon which a custom visual style can be built. |
| FaceOnly = 0x11 | Face properties only visual style. All non-face properties are set to inherit. |
| FacePattern = 15 | Visual style used to apply a face pattern. |
| Flat = 0 | Flat shaded visual style. |
| FlatWithEdges = 1 | Flat shaded visual style with edges displayed. |
| Gouraud = 2 | Gouraud shaded visual style. |
| GouraudWithEdges = 3 | Gouraud shaded visual style with edges displayed. |
| Hidden = 6 | Hidden visual style. |
| JitterOff = 20 | Edge style override visual style with jitter edges off. All other properties are set to inherit. |
| LinePattern = 14 | Visual style used to apply a line pattern. |
| OverhangOff = 0x15 | Edge style override visual style with overhang edges off. All other properties are set to inherit. |
| Realistic = 8 | Phong shaded visual style. |
| Shaded = 0x1b | shaded visual styleAcGiVisualStyle::kShaded |
| ShadedWithEdges = 0x1a | shade with edges visual styleAcGiVisualStyle::kShadedWithEdges |
| ShadesOfGray = 0x17 | shades of gary visual styleAcGiVisualStyle::kShadesOfGray |
| Sketchy = 0x18 | sketchy visual styleAcGiVisualStyle::kSketchy |
| Thicken = 13 | Visual style used for a thickening effect. |
| Wireframe2D = 4 | 2D wireframe visual style (using 2D graphics system). |
| Wireframe3D = 5 | 3D wireframe visual style (using 3D graphics system). |
| XRay = 0x19 | xray visual styleAcGiVisualStyle::kXRay |
