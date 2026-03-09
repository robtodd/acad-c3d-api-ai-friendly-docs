A collection of [Baseline](Baseline.md) objects.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public sealed class BaselineCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<Baseline>
```

#### Visual Basic

```
Public NotInheritable Class BaselineCollection _
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>] _
	Implements IEnumerable(Of Baseline)
```

#### Visual C++

```
public ref class BaselineCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<Baseline^>
```

## Remarks

The [Corridor](Corridor.md) object exposes a property 'Baselines', which
returns this collection to allow access to all the contained [Baseline](Baseline.md) objects.

## Inheritance Hierarchy

System.Object\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServices.BaselineCollection\

## See Also

[BaselineCollection Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/47853089-fd97-3eda-9f46-487eb7cbee4c.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)

[Baseline class](Baseline.md)

[Corridor class](Corridor.md)
