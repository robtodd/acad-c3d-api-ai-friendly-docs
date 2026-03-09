The CatchmentGroupCollection class.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        [Autodesk.Civil.DatabaseServicesTreeNodeCollectionBase](TreeNodeCollectionBase.md)\
          Autodesk.Civil.DatabaseServicesCatchmentGroupCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class CatchmentGroupCollection : TreeNodeCollectionBase
```

#### VB

```
Public NotInheritable Class CatchmentGroupCollection
	Inherits TreeNodeCollectionBase
```

#### C++

```
public ref class CatchmentGroupCollection sealed : public TreeNodeCollectionBase
```

The CatchmentGroupCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/518e0884-053b-82fc-a28a-347f89c5402e.htm) | Gets the number of objects in the collection.  (Inherited from [TreeNodeCollectionBase](TreeNodeCollectionBase.md)) |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/40a9cefd-5c16-f1cd-8e0c-52ffac86b2ad.htm) | (Inherited from [TreeNodeCollectionBase](TreeNodeCollectionBase.md)) |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/86410d85-a49a-52a5-c1b4-c3594ee1a0a6.htm) | (Inherited from [TreeNodeCollectionBase](TreeNodeCollectionBase.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d32efef6-ccc5-351f-f894-28b69398b01c.htm) | Creates a new catchment group and adds it to the database.  (Overrides [TreeNodeCollectionBaseAdd(String)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7e42d025-8193-eb47-f4b4-5f7cd7f8437f.htm)) |
|  | [Contains(ObjectId)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/fa461ea4-8267-72c8-47a9-48e78ccaed23.htm) | Determines whether an element specified by ObjectId is in the collection.  (Inherited from [TreeNodeCollectionBase](TreeNodeCollectionBase.md)) |
|  | [Contains(String)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/63e37e8d-09a6-8ec7-a2a7-d9762341c7c4.htm) | Determines whether an element is in the collection by its name.  (Inherited from [TreeNodeCollectionBase](TreeNodeCollectionBase.md)) |
|  | [ForceRemove](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d2d1dc59-04e5-11c8-dbd6-fc799f3d3de8.htm) | Deletes a catchment group by name and also delete all catchment objects belonging to it. |
|  | [GetCatchmentGroups](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/fa6532fe-89dd-3e3a-96f8-ee78d42b5269.htm) | Gets CatchmentGroupCollection from the database. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/3080b469-c675-e941-dda9-6a7a6268396f.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator for this collection.  (Inherited from [TreeNodeCollectionBase](TreeNodeCollectionBase.md)) |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/8b60ac0a-626c-baa6-26d5-87d2313ef7ef.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection.  (Inherited from [TreeNodeCollectionBase](TreeNodeCollectionBase.md)) |
|  | [Remove(Int32)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9d9a040d-dd6c-c8e8-6ff8-d386570fd968.htm) | Deletes a catchment group by index from the database.  (Overrides [TreeNodeCollectionBaseRemove(Int32)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f2ecd500-b6cc-8c74-b562-7e2ec342573e.htm)) |
|  | [Remove(String)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a2457375-1791-9a2d-90b4-f2b4c78d55f2.htm) | Deletes a catchment group by name from the database.  (Overrides [TreeNodeCollectionBaseRemove(String)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/8300fa06-75ae-a9c6-1e5e-baa6bab6b797.htm)) |
|  | [ToObjectIds](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e538479d-d035-dd0f-06ab-9aef81e94801.htm) | Gets the objectId collection of all objects in this collection.  (Inherited from [TreeNodeCollectionBase](TreeNodeCollectionBase.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
