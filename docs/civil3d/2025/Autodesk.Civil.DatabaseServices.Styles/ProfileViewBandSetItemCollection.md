This class represents a collection that stores all the band items for a profile view bandset style object.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServices.StylesBandSetItemCollection](BandSetItemCollection.md)\
    Autodesk.Civil.DatabaseServices.StylesProfileViewBandSetItemCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class ProfileViewBandSetItemCollection : BandSetItemCollection,
	IEnumerable<ProfileViewBandSetItem>
```

#### VB

```
Public NotInheritable Class ProfileViewBandSetItemCollection
	Inherits BandSetItemCollection
	Implements IEnumerable(Of ProfileViewBandSetItem)
```

#### C++

```
public ref class ProfileViewBandSetItemCollection sealed : public BandSetItemCollection,
	IEnumerable<ProfileViewBandSetItem^>
```

The ProfileViewBandSetItemCollection type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [ProfileViewBandSetItemCollection(BandLocationType)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/db2fcd03-ea56-de79-1dc5-c77018698f67.htm) | **Obsolete.** Initializes a new instance of the ProfileViewBandSetItemCollection class |
|  | [ProfileViewBandSetItemCollection(BandLocationType, ObjectId)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d4c1c3d3-0600-8b57-253e-68ee700bc882.htm) | Initializes a new instance of the ProfileViewBandSetItemCollection class |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/807c8ec3-e051-b846-ca39-456a76ea38c3.htm) | Gets the number of band objects in the collection.  (Inherited from [BandSetItemCollection](BandSetItemCollection.md)) |
|  | [Item](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/92d75fa3-f1b9-2610-0a22-a772babe0c52.htm) |  |
|  | [Location](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/68e5cdc5-1645-31cb-241e-c49a1d8881be.htm) | Gets the position of all the bands in the current collection, either the top or bottom of the view.  (Inherited from [BandSetItemCollection](BandSetItemCollection.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add(ObjectId)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7fbe9bde-78ea-cb06-d841-9fbf1a32f6c3.htm) | Creates a new band item with the given bandStyle ObjectId, adds it to the collection.  (Inherited from [BandSetItemCollection](BandSetItemCollection.md)) |
|  | [Add(Database, BandType, String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2fe20bc5-3f63-5c2e-0017-36ab6f935e96.htm) | **Obsolete.**  Creates a new profile view band set item with the given band type and name, adds it to the collection. |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c0b99def-0650-ffc8-904d-fceb60f54080.htm) | (Inherited from [BandSetItemCollection](BandSetItemCollection.md)) |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8a0b2d89-8a84-8a86-845b-c9327455975e.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator for this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/85f1d428-2cc5-c633-9659-efba5b1f7467.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |
|  | [RemoveAll](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a84b35af-acae-61f4-973a-e7f5fd49100c.htm) | Removes all the band items from the current collection.  (Inherited from [BandSetItemCollection](BandSetItemCollection.md)) |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/12d76a05-1df2-1785-0cf0-6ae5c0fcf3fe.htm) | Removes an band item from the current collection.  (Inherited from [BandSetItemCollection](BandSetItemCollection.md)) |
|  | [Swap](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/788cb03b-1918-c73d-84b7-e65bdccf851d.htm) | Switchs the position of band item by index.  (Inherited from [BandSetItemCollection](BandSetItemCollection.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
