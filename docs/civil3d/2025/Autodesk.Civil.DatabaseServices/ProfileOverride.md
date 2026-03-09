Object used to change the style or label set for a profile.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbGraph>]\
    [Autodesk.Civil.DatabaseServicesGraphOverride](GraphOverride.md)\
      Autodesk.Civil.DatabaseServicesProfileOverride\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class ProfileOverride : GraphOverride
```

#### VB

```
Public NotInheritable Class ProfileOverride
	Inherits GraphOverride
```

#### C++

```
public ref class ProfileOverride sealed : public GraphOverride
```

The ProfileOverride type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Draw](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/93866e8b-48aa-c35d-a64e-dbda9a28b14b.htm) | Gets or sets whether this entity will be drawn in the graph.  (Inherited from [GraphOverride](GraphOverride.md)) |
|  | [OverrideStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2396a8b9-e223-1dcb-67b8-9e5fc4fa42d0.htm) | Sets the override style of the entity.  (Overrides [GraphOverrideOverrideStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/686ee7af-4fa3-5faf-5b91-9b62fb9c9554.htm)) |
|  | [OverrideStyleName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e238eba0-dc5c-2cc3-3fcb-a61e174da9c0.htm) | Sets the override style of the entity.  (Overrides [GraphOverrideOverrideStyleName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5dafe05e-2c18-5ee0-efcd-08c27aca1260.htm)) |
|  | [ProfileId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9c84df8a-c075-4ace-6fd3-b235cf9bbf99.htm) | Gets the object id of the profile. |
|  | [ProfileName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/bc51d324-2eba-df77-b2e1-8c3c3f82334a.htm) | Gets the name of the profile. |
|  | [UseOverrideStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6f37bf64-736f-a050-7f0c-20dd913df2a5.htm) | Gets or sets whether to override style for the display of the entity.  (Inherited from [GraphOverride](GraphOverride.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetLabelGroupIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1df26807-5e92-f342-a7aa-2a02e96f6f70.htm) | **Obsolete.**  Gets the ObjectIdCollection of the Profile's label group. |
|  | [GetProfileLabelGroupIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5c4cb09d-7c6e-6c89-e3cb-4e1e8db25712.htm) | Gets the ObjectIdCollection of the Profile's label group. |

## Remarks

Each ProfileOverride object represents an individual profile in a profile view.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
