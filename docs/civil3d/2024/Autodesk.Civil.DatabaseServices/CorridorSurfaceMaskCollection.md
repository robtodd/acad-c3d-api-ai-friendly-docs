Collection of corridor surface mask (CorridorSurfaceMask) objects.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesCorridorSurfaceMaskCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class CorridorSurfaceMaskCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<CorridorSurfaceMask>
```

#### VB

```
Public NotInheritable Class CorridorSurfaceMaskCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
	Implements IEnumerable(Of CorridorSurfaceMask)
```

#### C++

```
public ref class CorridorSurfaceMaskCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<CorridorSurfaceMask^>
```

The CorridorSurfaceMaskCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ea9dab95-322d-4c91-d7e5-7a1d6dce2fe6.htm) | Gets the ID of the parent Corridor. |
|  | [Count](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e5095bdc-34b9-69c9-1aff-ef8bccda6439.htm) | Gets the number of CorridorSurfaceMask objects in the collection. |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/3b92aec4-b10a-1bac-3f94-648489029cec.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/fdf9edd2-8c3a-b683-141d-bc8219bd0749.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add(String)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/6ea58edd-f74c-0042-81d0-12027735fde4.htm) | Adds an empty mask with the given mask name. |
|  | [Add(String, ObjectId)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ea523a14-1b5c-7ef4-fdda-2dfb66199e97.htm) | Adds a mask with the given mask name and polyline. |
|  | [Add(String, Point3dCollection)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/574206cd-6a64-324d-e641-4694e612829f.htm) | Adds a mask with the given mask name and polygon points. |
|  | [Add(String, String)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/26e891d3-c0d3-1f14-e9e2-5b3e865a48d0.htm) | Adds a mask with the given mask name and feature line code. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5ae9cc47-6b8d-70dc-b10f-4281b1f21f3c.htm) | Implements the method declared in the IEnumerable<T> interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/91a8f1d9-cd8b-a1e0-613a-60869ea84a55.htm) | Implements the method declared in the IEnumerable interface. This method return an enumerator which can be used to enumerate this collection. |
|  | [MaskNames](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5d947fac-8b4e-1019-66df-31a5043af84a.htm) | Gets an array of mask names. |
|  | [Remove(CorridorSurfaceMask)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/00f46848-2857-6f7b-071c-03653cdf4f84.htm) | Removes the given CorridorSurfaceMask object. |
|  | [Remove(String)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c4f27e31-f977-7fc9-3437-fd7543460162.htm) | Removes a CorridorSurfaceMask object with the given name. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/48ac5824-c091-eb41-ceed-1de2c375d01e.htm) | Removes a CorridorSurfaceMask object by index. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
