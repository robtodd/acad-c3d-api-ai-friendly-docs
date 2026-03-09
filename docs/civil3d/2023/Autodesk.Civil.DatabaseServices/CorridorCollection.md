Represents the collection of Corridor objects in the drawing.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public sealed class CorridorCollection : [T:Autodesk.Civil.CivilWrapper<AcDbDatabase>],
	IEnumerable<ObjectId>
```

#### Visual Basic

```
Public NotInheritable Class CorridorCollection _
	Inherits [T:Autodesk.Civil.CivilWrapper<AcDbDatabase>] _
	Implements IEnumerable(Of ObjectId)
```

#### Visual C++

```
public ref class CorridorCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AcDbDatabase>],
	IEnumerable<ObjectId>
```

## Remarks

Exposed by the [CivilDocument](../Autodesk.Civil.ApplicationServices/CivilDocument.md) class through the
CorridorCollection property, this class provides an interface to create, access, and remove Corridor objects.

## Inheritance Hierarchy

System.Object\
  [T:Autodesk.Civil.CivilWrapper<AcDbDatabase>]\
    Autodesk.Civil.DatabaseServices.CorridorCollection\

## See Also

[CorridorCollection Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/2b3e4473-f60c-b401-f706-a44c81e5c8e5.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)

Corridor object
