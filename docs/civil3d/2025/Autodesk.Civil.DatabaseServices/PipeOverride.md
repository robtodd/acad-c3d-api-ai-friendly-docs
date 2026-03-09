Object used to change the style or label set for a pipe.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbGraph>]\
    [Autodesk.Civil.DatabaseServicesGraphOverride](GraphOverride.md)\
      Autodesk.Civil.DatabaseServicesPipeOverride\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class PipeOverride : GraphOverride
```

#### VB

```
Public NotInheritable Class PipeOverride
	Inherits GraphOverride
```

#### C++

```
public ref class PipeOverride sealed : public GraphOverride
```

The PipeOverride type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Draw](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/501ba050-e15b-aa57-4f63-257103a1c7b6.htm) | Gets or sets whether this entity will be drawn in the graph.  (Overrides [GraphOverrideDraw](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/93866e8b-48aa-c35d-a64e-dbda9a28b14b.htm)) |
|  | [OverrideStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2d865997-bb42-d169-cb02-3c5598d24cb8.htm) | Sets the override style of the entity.  (Overrides [GraphOverrideOverrideStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/686ee7af-4fa3-5faf-5b91-9b62fb9c9554.htm)) |
|  | [OverrideStyleName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d1da3ac2-3cc7-dd1f-e88a-a99650989640.htm) | Sets the override style of the entity.  (Overrides [GraphOverrideOverrideStyleName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5dafe05e-2c18-5ee0-efcd-08c27aca1260.htm)) |
|  | [PipeId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5f342d34-be30-48d2-9398-f839aaa89550.htm) | Gets the object id of the ProfileViewPart of pipe. |
|  | [PipeName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ab0f8a7a-8b20-d087-a948-6cb20e0446e9.htm) | Gets the name of the pipe. |
|  | [UseOverrideStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6f37bf64-736f-a050-7f0c-20dd913df2a5.htm) | Gets or sets whether to override style for the display of the entity.  (Inherited from [GraphOverride](GraphOverride.md)) |

## Remarks

Each PipeOverride object represents an individual pipe in a profile view.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
