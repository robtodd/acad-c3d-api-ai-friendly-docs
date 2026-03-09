A collection of ColumnStyle objects.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbScheduleTableStyle>]\
    Autodesk.Civil.DatabaseServices.StylesColumnStyleCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class ColumnStyleCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbScheduleTableStyle>],
	IEnumerable<ColumnStyle>
```

#### VB

```
Public NotInheritable Class ColumnStyleCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbScheduleTableStyle>]
	Implements IEnumerable(Of ColumnStyle)
```

#### C++

```
public ref class ColumnStyleCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbScheduleTableStyle>],
	IEnumerable<ColumnStyle^>
```

The ColumnStyleCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1c24af3d-efd3-4a5d-bc97-09ce58544136.htm) | Gets the number of column styles in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/18d3c835-3ff3-5044-bfd0-e57e270e9a91.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b06499d7-ec19-0eb9-635b-2a32383d339b.htm) | Adds a ColumnStyle to the collection using column width and value, 0 width for auto width. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/69ed45b1-1452-faa6-11e4-c5226aacbe5b.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator for this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/77bc8fa6-5702-d7aa-2485-ac883e9fc59a.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/edb57069-ff2c-343b-e8e2-617842860bfc.htm) | Removes column style by index in the collection, the first column of the collection cannot be removed. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
