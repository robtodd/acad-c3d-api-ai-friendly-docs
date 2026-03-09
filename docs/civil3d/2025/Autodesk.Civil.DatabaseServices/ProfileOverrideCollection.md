The ProfileOverride collection class represents the collection of all profiles listed in the ProfileView.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServicesGraphOverrideCollection](GraphOverrideCollectionItemType.md)[ProfileOverride](ProfileOverride.md)\
    Autodesk.Civil.DatabaseServicesProfileOverrideCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class ProfileOverrideCollection : GraphOverrideCollection<ProfileOverride>
```

#### VB

```
Public NotInheritable Class ProfileOverrideCollection
	Inherits GraphOverrideCollection(Of ProfileOverride)
```

#### C++

```
public ref class ProfileOverrideCollection sealed : public GraphOverrideCollection<ProfileOverride^>
```

The ProfileOverrideCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ClipGridAt](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/bcc03fdf-5467-f719-5ba6-b9b22f6e2fc3.htm) | Gets or sets which item controls the size of the graph view grid.  (Inherited from [GraphOverrideCollectionItemType](GraphOverrideCollectionItemType.md)) |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/96ceac29-5373-1cd9-097c-9e7e68ccf59c.htm) | Gets the count of override objects in the collection.  (Inherited from [GraphOverrideCollectionItemType](GraphOverrideCollectionItemType.md)) |
|  | [Item](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/69847128-ba10-c708-185e-cd5ddf5126f7.htm) | (Inherited from [GraphOverrideCollectionItemType](GraphOverrideCollectionItemType.md)) |
|  | [SplitAt](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b13d0c7d-077d-4c43-acb3-cf1cc4878bb6.htm) | Gets or sets which profile to favor when splitting a profile view containing multiple profiles. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/78919864-a953-0782-fd4d-cb490b66f7d5.htm) | (Inherited from [GraphOverrideCollectionItemType](GraphOverrideCollectionItemType.md)) |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9283b718-448d-19bd-015e-730ae55704d7.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection.  (Overrides [GraphOverrideCollectionItemTypeGetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5a37db49-d306-f48b-8ec6-8f2ba8c80232.htm)) |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/bb2358ca-bef3-6275-e501-5fb32a9079dd.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection.  (Inherited from [GraphOverrideCollectionItemType](GraphOverrideCollectionItemType.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
