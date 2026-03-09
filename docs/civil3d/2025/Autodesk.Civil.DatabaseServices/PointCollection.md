A collection of Roadway Point objects.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbEntity>]\
    Autodesk.Civil.DatabaseServicesPointCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class PointCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbEntity>],
	IEnumerable<Point>
```

#### VB

```
Public NotInheritable Class PointCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbEntity>]
	Implements IEnumerable(Of Point)
```

#### C++

```
public ref class PointCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbEntity>],
	IEnumerable<Point^>
```

The PointCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a2c76ea9-d3ae-36a6-fd25-9a02734eb515.htm) | Get the count of shape in the collection |
|  | [Item](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e4cb37f7-6980-abdb-ed10-62569d9477bc.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add(Double, Double, String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5c1749a0-30aa-904f-8ade-12c810c645a4.htm) | Constructor |
|  | [Add(Double, Double, String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/702da60e-f416-831b-205d-bfb49f561882.htm) | Constructor |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/25b45225-b130-2768-9399-4568b70a2290.htm) | Implements the method declared in the IEnumerable<T> interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6c4e472e-f23c-e3f7-bb8d-52fa573bf494.htm) | Implements the method declared in the IEnumerable interface. This method return an enumerator which can be used to enumerate this collection. |
|  | [Remove(Int32)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/44367e54-08f4-c83a-e352-905c74d36d7a.htm) | Remove the point from collection. |
|  | [Remove(Point)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b10a788d-1927-052a-1076-492d1e55cd5c.htm) | Remove the point from collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
