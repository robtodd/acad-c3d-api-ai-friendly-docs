This class encapsulates the collection of all PointDescriptionKeySet objects in a drawing.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesPointDescriptionKeySetCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class PointDescriptionKeySetCollection : IEnumerable<ObjectId>
```

#### VB

```
Public Class PointDescriptionKeySetCollection
	Implements IEnumerable(Of ObjectId)
```

#### C++

```
public ref class PointDescriptionKeySetCollection : IEnumerable<ObjectId>
```

The PointDescriptionKeySetCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/715f7d8f-f6a1-7920-946e-38c79582529b.htm) | Returns the number of PointDescriptionKeySet objects in the collection. |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bc6fd48c-3cb2-2d6d-480c-d980998a12b5.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4e0a570b-85cd-8632-3995-be0872685250.htm) |  |
|  | [SearchOrder](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6651d2d5-3ef8-3d76-242f-d3f9f48281d5.htm) | Gets or sets the order of description key sets. The DescritpionKeySet at the top of the list is searched first. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/988e8bf7-355f-47bd-4802-df013c0aade2.htm) | Adds a new PointDescriptionKeySet object to the drawing. |
|  | [Clear](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b5431fbb-0760-ced2-10ba-b3e8bc5d2d32.htm) | Removes all PointDescriptionKeySet objects from the drawing. |
|  | [Contains(ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/55c15705-9012-2648-6e43-845682633a7a.htm) | Indicates whether an element specified by ObjectId exists in the collection. |
|  | [Contains(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ff6e00a4-5c8e-8f25-6961-cf0bf35f8665.htm) | Indicates whether an element specified by name exists in the collection. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/19097058-2f07-7903-b8fa-1f127962dd3d.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator for this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bb714bc1-cd99-6605-cad7-fb4eb6f83187.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |
|  | [GetPointDescriptionKeySets](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4fb57c3d-a5f6-a450-88e5-4b368fb15291.htm) | Gets the PointDescriptionKeySetCollection object for a drawing. |
|  | [Remove(ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/65e99885-bc5c-92e8-fbc7-41df034bd6af.htm) | Removes a PointDescriptionKeySet object specified by ObjectId from the drawing. |
|  | [Remove(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/70ade9e2-924b-2a7c-be21-a13fc9c7b689.htm) | Removes a PointDescriptionKeySet object specified by name from the drawing. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/03e99239-6062-b234-cbfa-5ea83c65c00f.htm) | Removes a PointDescriptionKeySet object specified by index from the drawing. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
