The SectionViewBandSetItemCollectione wrapper class.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServices.StylesBandSetItemCollection](BandSetItemCollection.md)\
    Autodesk.Civil.DatabaseServices.StylesSectionViewBandSetItemCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class SectionViewBandSetItemCollection : BandSetItemCollection,
	IEnumerable<SectionViewBandSetItem>
```

#### VB

```
Public NotInheritable Class SectionViewBandSetItemCollection
	Inherits BandSetItemCollection
	Implements IEnumerable(Of SectionViewBandSetItem)
```

#### C++

```
public ref class SectionViewBandSetItemCollection sealed : public BandSetItemCollection,
	IEnumerable<SectionViewBandSetItem^>
```

The SectionViewBandSetItemCollection type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [SectionViewBandSetItemCollection(BandLocationType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/30ebdcb8-bf26-eb06-b391-493d927612b5.htm) | **Obsolete.** Initializes a new instance of the SectionViewBandSetItemCollection class |
|  | [SectionViewBandSetItemCollection(BandLocationType, ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c962efcc-2479-b2bf-5254-2343c6af5a00.htm) | Initializes a new instance of the SectionViewBandSetItemCollection class |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/807c8ec3-e051-b846-ca39-456a76ea38c3.htm) | Gets the number of band objects in the collection.  (Inherited from [BandSetItemCollection](BandSetItemCollection.md)) |
|  | [Item](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/04cdd894-ea6e-c558-ac50-2bc38e744f92.htm) |  |
|  | [Location](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/68e5cdc5-1645-31cb-241e-c49a1d8881be.htm) | Gets the position of all the bands in the current collection, either the top or bottom of the view.  (Inherited from [BandSetItemCollection](BandSetItemCollection.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add(ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7fbe9bde-78ea-cb06-d841-9fbf1a32f6c3.htm) | Creates a new band item with the given bandStyle ObjectId, adds it to the collection.  (Inherited from [BandSetItemCollection](BandSetItemCollection.md)) |
|  | [Add(Database, BandType, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4a356c3f-6ac6-3d59-d306-ddbdfd91c49d.htm) | **Obsolete.**  Creates a new section view band set item with the given band type and name, adds it to the collection, and returns a pointer to the new instance. |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c0b99def-0650-ffc8-904d-fceb60f54080.htm) | (Inherited from [BandSetItemCollection](BandSetItemCollection.md)) |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a6bf24fc-5478-d7d3-b40c-ed870155770b.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator for this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/226137b3-8556-d198-30e1-538840478bbc.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |
|  | [RemoveAll](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a84b35af-acae-61f4-973a-e7f5fd49100c.htm) | Removes all the band items from the current collection.  (Inherited from [BandSetItemCollection](BandSetItemCollection.md)) |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/12d76a05-1df2-1785-0cf0-6ae5c0fcf3fe.htm) | Removes an band item from the current collection.  (Inherited from [BandSetItemCollection](BandSetItemCollection.md)) |
|  | [Swap](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/788cb03b-1918-c73d-84b7-e65bdccf851d.htm) | Switchs the position of band item by index.  (Inherited from [BandSetItemCollection](BandSetItemCollection.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
