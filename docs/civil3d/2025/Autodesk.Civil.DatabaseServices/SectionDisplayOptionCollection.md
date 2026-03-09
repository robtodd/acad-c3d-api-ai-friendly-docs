## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServicesGraphDisplayOptionCollection](GraphDisplayOptionCollectionItemType.md)[SectionDisplayOption](SectionDisplayOption.md)\
    Autodesk.Civil.DatabaseServicesSectionDisplayOptionCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class SectionDisplayOptionCollection : GraphDisplayOptionCollection<SectionDisplayOption>,
	IDisposable
```

#### VB

```
Public NotInheritable Class SectionDisplayOptionCollection
	Inherits GraphDisplayOptionCollection(Of SectionDisplayOption)
	Implements IDisposable
```

#### C++

```
public ref class SectionDisplayOptionCollection sealed : public GraphDisplayOptionCollection<SectionDisplayOption^>,
	IDisposable
```

The SectionDisplayOptionCollection type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [SectionDisplayOptionCollection](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1a72168f-2d45-6b87-f3c1-2a9b174f8248.htm) | Construct function using a sample line object id. |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ClipGridAt](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5c59316c-91f3-0161-2545-e1f369ec33c9.htm) | Gets or sets which item controls the size of the graph view grid, according to the source name  (Inherited from [GraphDisplayOptionCollectionItemType](GraphDisplayOptionCollectionItemType.md)) |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/bc53b885-fb92-5a1f-b4e5-73997f8cd284.htm) | Gets the count of the objects in the collection.  (Inherited from [GraphDisplayOptionCollectionItemType](GraphDisplayOptionCollectionItemType.md)) |
|  | [Item](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/34e430b1-0f7f-9d43-5972-6ddeeb01904c.htm) | (Inherited from [GraphDisplayOptionCollectionItemType](GraphDisplayOptionCollectionItemType.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8471d8c3-323f-b9c7-e242-18b10edf725e.htm) | Releases all resources used by the SectionDisplayOptionCollection |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ec15dadb-0e18-bc65-5f0f-67d2d2dde2e5.htm) | (Overrides [GraphDisplayOptionCollectionItemTypeGetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/146b4573-3b00-0e49-8f32-de28b2a92056.htm)) |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4c855ced-ec15-9ec5-4d21-6e2fc64a32b8.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection.  (Inherited from [GraphDisplayOptionCollectionItemType](GraphDisplayOptionCollectionItemType.md)) |
|  | [SetLabelSet](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/32eaab14-2855-506b-3625-d2b7ae78ab56.htm) | Set label set for all section sources in this collection, if section sources are applicable for setting label set. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
