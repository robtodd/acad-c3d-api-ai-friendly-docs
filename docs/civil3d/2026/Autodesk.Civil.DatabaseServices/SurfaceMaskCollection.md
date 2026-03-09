This class encapsulates a surface's masks list.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesSurfaceMaskCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class SurfaceMaskCollection : IEnumerable<SurfaceMask>
```

#### VB

```
Public NotInheritable Class SurfaceMaskCollection
	Implements IEnumerable(Of SurfaceMask)
```

#### C++

```
public ref class SurfaceMaskCollection sealed : IEnumerable<SurfaceMask^>
```

The SurfaceMaskCollection type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [SurfaceMaskCollection](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1ada8ce2-1d59-fc42-f575-6290dd855ebc.htm) | Initializes a new instance of the SurfaceMaskCollection class |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1725e7c6-dd38-32a0-bd78-d905b78a7705.htm) | Gets the number of SurfaceMask objects in the collection. |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9b1564ac-090c-0f7e-7765-f03155652a04.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6346a574-7ad9-4690-b181-a8214bf4f95f.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e31fe0d0-b8cf-b347-57be-7e91e742af60.htm) | Adds a SurfaceMask to the collection. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8f09b35a-f666-8675-4216-6e9f1f65b83a.htm) | Implements the method declared in the IEnumerable<T> interface. This method return an enumertor which can be used to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d045e178-4284-47e6-8ff3-55136f29a5f9.htm) | Implements the method declared in the IEnumerable interface. This method return an enumertor which can be used to enumerate this collection. |
|  | [IndexOf](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/60a736af-4d7d-221e-1678-6e9e149e8615.htm) | Gets the index of the specified mask in the mask collection. |
|  | [MoveDown](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/18e09a8e-76f5-870c-18a7-a9e3c13e3dd9.htm) | Moves the specfied mask to its next position in the mask collection. |
|  | [MoveUp](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2cc171ec-b843-a7e0-d167-69f39f4af8f2.htm) | Moves the specfied mask to its previous position in the mask collection. |
|  | [Remove](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b5ea444f-8403-3351-6073-636e63157e48.htm) | Removes the specified mask from the mask collection. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e7472976-28b5-f0df-2b48-174cb9b39205.htm) | Removes the mask at the specified index in the mask collection. |
|  | [Swap](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9c770883-247f-fdd7-e3e0-df017bc7e103.htm) | Swaps the indexs of two specified masks in the mask collection, changing their order. |

## Remarks

The masks in the list are ordered by display priority. The first item has the highest display priority and is drawn on top of any overlapping masks.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
