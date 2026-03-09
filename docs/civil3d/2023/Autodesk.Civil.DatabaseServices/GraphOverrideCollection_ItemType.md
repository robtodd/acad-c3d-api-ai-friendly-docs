The GraphOverride collection class represents the collection of all override items listed in the Graph.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public abstract class GraphOverrideCollection<ItemType> : IEnumerable<ItemType>,
	IDisposable
where ItemType : GraphOverride
```

#### Visual Basic

```
Public MustInherit Class GraphOverrideCollection(Of ItemType As GraphOverride) _
	Implements IEnumerable(Of ItemType), IDisposable
```

#### Visual C++

```
generic<typename ItemType>
where ItemType : GraphOverride
public ref class GraphOverrideCollection abstract : IEnumerable<ItemType>,
	IDisposable
```

## Type Parameters

ItemType

## Inheritance Hierarchy

System.Object\
  Autodesk.Civil.DatabaseServices.GraphOverrideCollection<ItemType>\
    [Autodesk.Civil.DatabaseServices.PipeOverrideCollection](PipeOverrideCollection.md)\
    [Autodesk.Civil.DatabaseServices.ProfileOverrideCollection](ProfileOverrideCollection.md)\
    [Autodesk.Civil.DatabaseServices.SectionOverrideCollection](SectionOverrideCollection.md)\
    [Autodesk.Civil.DatabaseServices.StructureOverrideCollection](StructureOverrideCollection.md)\

## See Also

[GraphOverrideCollection<ItemType> Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/3f4a59d7-3315-9330-45b3-b4b4fe73cba7.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
