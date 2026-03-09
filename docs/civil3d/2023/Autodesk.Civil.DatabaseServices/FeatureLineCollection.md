Collection of feature lines that share a particular code. Multiple points in a single assembly may contain the same code, so feature lines can branch along a corridor. This collection represents a single interconnected series of feature lines branches.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public sealed class FeatureLineCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<CorridorFeatureLine>
```

#### Visual Basic

```
Public NotInheritable Class FeatureLineCollection _
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>] _
	Implements IEnumerable(Of CorridorFeatureLine)
```

#### Visual C++

```
public ref class FeatureLineCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<CorridorFeatureLine^>
```

## Inheritance Hierarchy

System.Object\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServices.FeatureLineCollection\

## See Also

[FeatureLineCollection Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/0b00c08e-2326-3914-559a-a9cf2b99076b.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
