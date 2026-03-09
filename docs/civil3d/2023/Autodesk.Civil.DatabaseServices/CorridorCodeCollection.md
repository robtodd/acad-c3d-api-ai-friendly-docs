A collection of strings containing corridor codes. A code is used to identify common calculated points in applied assemblies in a corridor. For example, a code can be used to identify the inside upper edge of a sidewalk in each assembly. Points that share a particular code can be connected to form feature lines (FeatureLine).

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public sealed class CorridorCodeCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<string>
```

#### Visual Basic

```
Public NotInheritable Class CorridorCodeCollection _
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>] _
	Implements IEnumerable(Of String)
```

#### Visual C++

```
public ref class CorridorCodeCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<String^>
```

## Inheritance Hierarchy

System.Object\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServices.CorridorCodeCollection\

## See Also

[CorridorCodeCollection Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/acb623f6-4b46-9c1d-3426-944ba1cb7870.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
