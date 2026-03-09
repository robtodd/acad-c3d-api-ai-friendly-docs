Object used to change the style for a structure.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbGraph>]\
    [Autodesk.Civil.DatabaseServicesGraphOverride](GraphOverride.md)\
      Autodesk.Civil.DatabaseServicesStructureOverride\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class StructureOverride : GraphOverride
```

#### VB

```
Public NotInheritable Class StructureOverride
	Inherits GraphOverride
```

#### C++

```
public ref class StructureOverride sealed : public GraphOverride
```

The StructureOverride type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Draw](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4ac7ca1c-3ca7-bf9f-be27-1aa9227e4abd.htm) | Gets or sets whether this entity will be drawn in the graph.  (Overrides [GraphOverrideDraw](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/93866e8b-48aa-c35d-a64e-dbda9a28b14b.htm)) |
|  | [OverrideStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6c914ca6-f41b-ef75-86e9-27a538e7d3d6.htm) | Sets the override style of the entity.  (Overrides [GraphOverrideOverrideStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/686ee7af-4fa3-5faf-5b91-9b62fb9c9554.htm)) |
|  | [OverrideStyleName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2825f462-3f8f-df20-d72f-3777a08c209f.htm) | Sets the override style of the entity.  (Overrides [GraphOverrideOverrideStyleName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5dafe05e-2c18-5ee0-efcd-08c27aca1260.htm)) |
|  | [StructId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b74f73ea-f4c1-4497-60df-778cd6af1e49.htm) | Gets the object id of the ProfileViewPart of structure. |
|  | [StructName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/aafa57a4-1ae7-529a-b289-7a8d8aeecd3e.htm) | Gets the name of the structure. |
|  | [UseOverrideStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6f37bf64-736f-a050-7f0c-20dd913df2a5.htm) | Gets or sets whether to override style for the display of the entity.  (Inherited from [GraphOverride](GraphOverride.md)) |

## Remarks

Each StructOverride object represents an individual structure in a profile view.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
