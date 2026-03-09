This class represents a collection of band items for a SectionView object.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServices.StylesBandSetItemCollection](../Autodesk.Civil.DatabaseServices.Styles/BandSetItemCollection.md)\
    Autodesk.Civil.DatabaseServicesSectionViewBandItemCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class SectionViewBandItemCollection : BandSetItemCollection,
	IEnumerable<SectionViewBandItem>
```

#### VB

```
Public NotInheritable Class SectionViewBandItemCollection
	Inherits BandSetItemCollection
	Implements IEnumerable(Of SectionViewBandItem)
```

#### C++

```
public ref class SectionViewBandItemCollection sealed : public BandSetItemCollection,
	IEnumerable<SectionViewBandItem^>
```

The SectionViewBandItemCollection type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [SectionViewBandItemCollection](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/25be0f16-7654-9249-8ecd-e3e7a7799b9d.htm) | Initializes a new instance of the SectionViewBandItemCollection class |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/807c8ec3-e051-b846-ca39-456a76ea38c3.htm) | Gets the number of band objects in the collection.  (Inherited from [BandSetItemCollection](../Autodesk.Civil.DatabaseServices.Styles/BandSetItemCollection.md)) |
|  | [Item](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0587604b-23db-40b4-8842-a1a17b172cd9.htm) |  |
|  | [Location](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/68e5cdc5-1645-31cb-241e-c49a1d8881be.htm) | Gets the position of all the bands in the current collection, either the top or bottom of the view.  (Inherited from [BandSetItemCollection](../Autodesk.Civil.DatabaseServices.Styles/BandSetItemCollection.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7fbe9bde-78ea-cb06-d841-9fbf1a32f6c3.htm) | Creates a new band item with the given bandStyle ObjectId, adds it to the collection.  (Inherited from [BandSetItemCollection](../Autodesk.Civil.DatabaseServices.Styles/BandSetItemCollection.md)) |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c0b99def-0650-ffc8-904d-fceb60f54080.htm) | (Inherited from [BandSetItemCollection](../Autodesk.Civil.DatabaseServices.Styles/BandSetItemCollection.md)) |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/29bd5566-452c-b05d-d99b-cc8a0786848e.htm) | Implements the method declared in the IEnumerable(of T) interface. This method returns an enumerator for this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c14f2f4a-2c5a-485b-28d6-4e9aafbd44e0.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |
|  | [RemoveAll](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a84b35af-acae-61f4-973a-e7f5fd49100c.htm) | Removes all the band items from the current collection.  (Inherited from [BandSetItemCollection](../Autodesk.Civil.DatabaseServices.Styles/BandSetItemCollection.md)) |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/12d76a05-1df2-1785-0cf0-6ae5c0fcf3fe.htm) | Removes an band item from the current collection.  (Inherited from [BandSetItemCollection](../Autodesk.Civil.DatabaseServices.Styles/BandSetItemCollection.md)) |
|  | [Swap](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/788cb03b-1918-c73d-84b7-e65bdccf851d.htm) | Switchs the position of band item by index.  (Inherited from [BandSetItemCollection](../Autodesk.Civil.DatabaseServices.Styles/BandSetItemCollection.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
