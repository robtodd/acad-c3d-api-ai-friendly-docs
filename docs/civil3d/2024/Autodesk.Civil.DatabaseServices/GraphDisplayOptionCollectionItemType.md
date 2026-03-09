The GraphDisplayOption collection class represents the collection of all graph display options used for Graph.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesGraphDisplayOptionCollectionItemType\
    [Autodesk.Civil.DatabaseServicesSectionDisplayOptionCollection](SectionDisplayOptionCollection.md)\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public abstract class GraphDisplayOptionCollection<ItemType> : IEnumerable<ItemType>
where ItemType : GraphDisplayOption
```

#### VB

```
Public MustInherit Class GraphDisplayOptionCollection(Of ItemType As GraphDisplayOption)
	Implements IEnumerable(Of ItemType)
```

#### C++

```
generic<typename ItemType>
where ItemType : GraphDisplayOption
public ref class GraphDisplayOptionCollection abstract : IEnumerable<ItemType>
```

#### Type Parameters

ItemType

The GraphDisplayOptionCollectionItemType type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ClipGridAt](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5c59316c-91f3-0161-2545-e1f369ec33c9.htm) | Gets or sets which item controls the size of the graph view grid, according to the source name |
|  | [Count](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/bc53b885-fb92-5a1f-b4e5-73997f8cd284.htm) | Gets the count of the objects in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/34e430b1-0f7f-9d43-5972-6ddeeb01904c.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/146b4573-3b00-0e49-8f32-de28b2a92056.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4c855ced-ec15-9ec5-4d21-6e2fc64a32b8.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
