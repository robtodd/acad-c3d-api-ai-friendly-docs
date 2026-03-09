This class represents a collection that stores all the band items for a ProfileView object.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServices.StylesBandSetItemCollection](../Autodesk.Civil.DatabaseServices.Styles/BandSetItemCollection.md)\
    Autodesk.Civil.DatabaseServicesProfileViewBandItemCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class ProfileViewBandItemCollection : BandSetItemCollection,
	IEnumerable<ProfileViewBandItem>
```

#### VB

```
Public NotInheritable Class ProfileViewBandItemCollection
	Inherits BandSetItemCollection
	Implements IEnumerable(Of ProfileViewBandItem)
```

#### C++

```
public ref class ProfileViewBandItemCollection sealed : public BandSetItemCollection,
	IEnumerable<ProfileViewBandItem^>
```

The ProfileViewBandItemCollection type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [ProfileViewBandItemCollection](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9eee2350-7639-1838-f2cc-826166722a7e.htm) | Initializes a new instance of the ProfileViewBandItemCollection class |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/807c8ec3-e051-b846-ca39-456a76ea38c3.htm) | Gets the number of band objects in the collection.  (Inherited from [BandSetItemCollection](../Autodesk.Civil.DatabaseServices.Styles/BandSetItemCollection.md)) |
|  | [Item](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/fa2e179e-6b17-069f-d9d4-c18ca9971424.htm) |  |
|  | [Location](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/68e5cdc5-1645-31cb-241e-c49a1d8881be.htm) | Gets the position of all the bands in the current collection, either the top or bottom of the view.  (Inherited from [BandSetItemCollection](../Autodesk.Civil.DatabaseServices.Styles/BandSetItemCollection.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add(ObjectId)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7fbe9bde-78ea-cb06-d841-9fbf1a32f6c3.htm) | Creates a new band item with the given bandStyle ObjectId, adds it to the collection.  (Inherited from [BandSetItemCollection](../Autodesk.Civil.DatabaseServices.Styles/BandSetItemCollection.md)) |
|  | [Add(BandType, String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/94862112-cac9-9dba-0c66-804cbf5c0712.htm) | **Obsolete.**  Creates a new profile view band item with the given band type and name, adds it to the collection. |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c0b99def-0650-ffc8-904d-fceb60f54080.htm) | (Inherited from [BandSetItemCollection](../Autodesk.Civil.DatabaseServices.Styles/BandSetItemCollection.md)) |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/dac1df67-36ae-96f4-b733-f0b8a34cf426.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator for this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2f002692-14f1-01e7-ce22-78f00801af11.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |
|  | [RemoveAll](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a84b35af-acae-61f4-973a-e7f5fd49100c.htm) | Removes all the band items from the current collection.  (Inherited from [BandSetItemCollection](../Autodesk.Civil.DatabaseServices.Styles/BandSetItemCollection.md)) |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/12d76a05-1df2-1785-0cf0-6ae5c0fcf3fe.htm) | Removes an band item from the current collection.  (Inherited from [BandSetItemCollection](../Autodesk.Civil.DatabaseServices.Styles/BandSetItemCollection.md)) |
|  | [Swap](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/788cb03b-1918-c73d-84b7-e65bdccf851d.htm) | Switchs the position of band item by index.  (Inherited from [BandSetItemCollection](../Autodesk.Civil.DatabaseServices.Styles/BandSetItemCollection.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
