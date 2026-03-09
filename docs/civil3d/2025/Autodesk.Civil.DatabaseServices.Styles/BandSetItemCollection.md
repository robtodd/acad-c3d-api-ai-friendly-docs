This class stores all the band items, serves as a base class for the profile/section view band items collection.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServices.StylesBandSetItemCollection\
    [Autodesk.Civil.DatabaseServicesProfileViewBandItemCollection](../Autodesk.Civil.DatabaseServices/ProfileViewBandItemCollection.md)\
    [Autodesk.Civil.DatabaseServicesSectionViewBandItemCollection](../Autodesk.Civil.DatabaseServices/SectionViewBandItemCollection.md)\
    [Autodesk.Civil.DatabaseServices.StylesProfileViewBandSetItemCollection](ProfileViewBandSetItemCollection.md)\
    [Autodesk.Civil.DatabaseServices.StylesSectionViewBandSetItemCollection](SectionViewBandSetItemCollection.md)\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public abstract class BandSetItemCollection : IDisposable
```

#### VB

```
Public MustInherit Class BandSetItemCollection
	Implements IDisposable
```

#### C++

```
public ref class BandSetItemCollection abstract : IDisposable
```

The BandSetItemCollection type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [BandSetItemCollection](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9ee9f71c-2f80-090a-7020-75220c2d940d.htm) | Initializes a new instance of the BandSetItemCollection class |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/807c8ec3-e051-b846-ca39-456a76ea38c3.htm) | Gets the number of band objects in the collection. |
|  | [Location](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/68e5cdc5-1645-31cb-241e-c49a1d8881be.htm) | Gets the position of all the bands in the current collection, either the top or bottom of the view. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7fbe9bde-78ea-cb06-d841-9fbf1a32f6c3.htm) | Creates a new band item with the given bandStyle ObjectId, adds it to the collection. |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c0b99def-0650-ffc8-904d-fceb60f54080.htm) | Releases all resources used by the BandSetItemCollection |
|  | [RemoveAll](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a84b35af-acae-61f4-973a-e7f5fd49100c.htm) | Removes all the band items from the current collection. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/12d76a05-1df2-1785-0cf0-6ae5c0fcf3fe.htm) | Removes an band item from the current collection. |
|  | [Swap](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/788cb03b-1918-c73d-84b7-e65bdccf851d.htm) | Switchs the position of band item by index. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
