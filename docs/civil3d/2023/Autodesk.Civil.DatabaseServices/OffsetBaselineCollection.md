Exposed by the [Corridor](Corridor.md) object, it contains the
collection of [OffsetBaseline](OffsetBaseline.md) objects for the corridor.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public sealed class OffsetBaselineCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<OffsetBaseline>
```

#### Visual Basic

```
Public NotInheritable Class OffsetBaselineCollection _
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>] _
	Implements IEnumerable(Of OffsetBaseline)
```

#### Visual C++

```
public ref class OffsetBaselineCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<OffsetBaseline^>
```

## Remarks

There are two kinds of offset baselines, OffsetBaseline and HardcodedOffsetBaseline, and this collection
provides access to both.

## Inheritance Hierarchy

System.Object\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServices.OffsetBaselineCollection\

## See Also

[OffsetBaselineCollection Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/8d9ea7fb-d5ec-1bb5-943b-e303ca639fc1.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)

[OffsetBaseline class.](OffsetBaseline.md)
