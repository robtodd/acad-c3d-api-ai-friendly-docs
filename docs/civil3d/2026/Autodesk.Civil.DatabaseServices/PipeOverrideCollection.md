The PipeOverrideCollection collection class represents the collection of all pipes listed in the ProfileView.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServicesGraphOverrideCollection](GraphOverrideCollectionItemType.md)[PipeOverride](PipeOverride.md)\
    Autodesk.Civil.DatabaseServicesPipeOverrideCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class PipeOverrideCollection : GraphOverrideCollection<PipeOverride>
```

#### VB

```
Public NotInheritable Class PipeOverrideCollection
	Inherits GraphOverrideCollection(Of PipeOverride)
```

#### C++

```
public ref class PipeOverrideCollection sealed : public GraphOverrideCollection<PipeOverride^>
```

The PipeOverrideCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ClipGridAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bcc03fdf-5467-f719-5ba6-b9b22f6e2fc3.htm) | Gets or sets which item controls the size of the graph view grid.  (Inherited from [GraphOverrideCollectionItemType](GraphOverrideCollectionItemType.md)) |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/96ceac29-5373-1cd9-097c-9e7e68ccf59c.htm) | Gets the count of override objects in the collection.  (Inherited from [GraphOverrideCollectionItemType](GraphOverrideCollectionItemType.md)) |
|  | [Item](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/69847128-ba10-c708-185e-cd5ddf5126f7.htm) | (Inherited from [GraphOverrideCollectionItemType](GraphOverrideCollectionItemType.md)) |
|  | [SplitAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/97b8dba1-3124-bbe5-44e6-a7fe41efbbec.htm) | **Obsolete.**  Gets or sets which pipe to favor when splitting a profile view containing multiple pipes. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/78919864-a953-0782-fd4d-cb490b66f7d5.htm) | (Inherited from [GraphOverrideCollectionItemType](GraphOverrideCollectionItemType.md)) |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/301270c9-460e-290b-aa2c-c7faabd10e08.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection.  (Overrides [GraphOverrideCollectionItemTypeGetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5a37db49-d306-f48b-8ec6-8f2ba8c80232.htm)) |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bb2358ca-bef3-6275-e501-5fb32a9079dd.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection.  (Inherited from [GraphOverrideCollectionItemType](GraphOverrideCollectionItemType.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
