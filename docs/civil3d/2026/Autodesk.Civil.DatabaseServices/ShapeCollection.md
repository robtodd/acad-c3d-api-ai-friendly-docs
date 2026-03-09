A collection of Roadway Shape objects.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbEntity>]\
    Autodesk.Civil.DatabaseServicesShapeCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class ShapeCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbEntity>],
	IEnumerable<Shape>
```

#### VB

```
Public NotInheritable Class ShapeCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbEntity>]
	Implements IEnumerable(Of Shape)
```

#### C++

```
public ref class ShapeCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbEntity>],
	IEnumerable<Shape^>
```

The ShapeCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fa72e913-cb79-c79d-4906-3ef7541da559.htm) | Get the count of shape in the collection |
|  | [Item](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5fab1436-0965-992a-b4b1-0a8a942d8b4c.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add(Link, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d48f8ff7-f376-bb06-fd5c-1e62155cf76a.htm) | Add a shape. |
|  | [Add(Link, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ccb79918-a9d5-c9a9-b75c-60b197324787.htm) | Add a shape. |
|  | [Add(Link, Link, Link, Link, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/05ca9c4c-8902-a2f8-c1d9-6fafe17a7976.htm) | Add a shape. In most cases, a shape is defined by 4 links. |
|  | [Add(Link, Link, Link, Link, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a62b3627-b07b-def7-b658-c5affa629abf.htm) | Add a shape. In most cases, a shape is defined by 4 links. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2f6af8ea-7caa-2ce0-eb84-08b73e687340.htm) | Implements the method declared in the IEnumerable<T> interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/aed4d617-4ba1-983c-6f03-7f14b2479bd3.htm) | Implements the method declared in the IEnumerable interface. This method return an enumerator which can be used to enumerate this collection. |
|  | [Remove(Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8f41b8f3-5621-5fa7-da66-7280f137856c.htm) | Remove the Shape from collection. |
|  | [Remove(Shape)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bfdf9e21-4a46-d468-71c0-084803057e21.htm) | Remove the Shape from collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
