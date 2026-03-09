The GraphOverride collection class represents the collection of all override items listed in the Graph.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesGraphOverrideCollectionItemType\
    [More](#fullInheritance)\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public abstract class GraphOverrideCollection<ItemType> : IEnumerable<ItemType>,
	IDisposable
where ItemType : GraphOverride
```

#### VB

```
Public MustInherit Class GraphOverrideCollection(Of ItemType As GraphOverride)
	Implements IEnumerable(Of ItemType), IDisposable
```

#### C++

```
generic<typename ItemType>
where ItemType : GraphOverride
public ref class GraphOverrideCollection abstract : IEnumerable<ItemType>,
	IDisposable
```

#### Type Parameters

ItemType

The GraphOverrideCollectionItemType type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ClipGridAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bcc03fdf-5467-f719-5ba6-b9b22f6e2fc3.htm) | Gets or sets which item controls the size of the graph view grid. |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/96ceac29-5373-1cd9-097c-9e7e68ccf59c.htm) | Gets the count of override objects in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/69847128-ba10-c708-185e-cd5ddf5126f7.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/78919864-a953-0782-fd4d-cb490b66f7d5.htm) | Releases all resources used by the GraphOverrideCollectionItemType |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5a37db49-d306-f48b-8ec6-8f2ba8c80232.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bb2358ca-bef3-6275-e501-5fb32a9079dd.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesGraphOverrideCollectionItemType\
    [Autodesk.Civil.DatabaseServicesPipeOverrideCollection](PipeOverrideCollection.md)\
    [Autodesk.Civil.DatabaseServicesPressureAppurtenanceOverrideCollection](PressureAppurtenanceOverrideCollection.md)\
    [Autodesk.Civil.DatabaseServicesPressureFittingOverrideCollection](PressureFittingOverrideCollection.md)\
    [Autodesk.Civil.DatabaseServicesPressurePipeOverrideCollection](PressurePipeOverrideCollection.md)\
    [Autodesk.Civil.DatabaseServicesProfileOverrideCollection](ProfileOverrideCollection.md)\
    [Autodesk.Civil.DatabaseServicesSectionOverrideCollection](SectionOverrideCollection.md)\
    [Autodesk.Civil.DatabaseServicesStructureOverrideCollection](StructureOverrideCollection.md)\
