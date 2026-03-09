Object used to change the style for a pressure pipe.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbGraph>]\
    [Autodesk.Civil.DatabaseServicesGraphOverride](GraphOverride.md)\
      Autodesk.Civil.DatabaseServicesPressurePipeOverride\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccPressurePipesMgd (in AeccPressurePipesMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class PressurePipeOverride : GraphOverride
```

#### VB

```
Public NotInheritable Class PressurePipeOverride
	Inherits GraphOverride
```

#### C++

```
public ref class PressurePipeOverride sealed : public GraphOverride
```

The PressurePipeOverride type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Draw](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/492e9392-4ac1-2514-9dfe-572261ef82c2.htm) | Gets or sets whether the pressure pipe will be drawn in the graph.  (Overrides [GraphOverrideDraw](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/93866e8b-48aa-c35d-a64e-dbda9a28b14b.htm)) |
|  | [OverrideStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c727c763-63c2-9f53-c599-3e9758a25774.htm) | Sets the override style of the pressure pipe.  (Overrides [GraphOverrideOverrideStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/686ee7af-4fa3-5faf-5b91-9b62fb9c9554.htm)) |
|  | [OverrideStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ebacb9ac-4592-8210-30bf-ee59b72391ad.htm) | Sets the override style of the pressure pipe.  (Overrides [GraphOverrideOverrideStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5dafe05e-2c18-5ee0-efcd-08c27aca1260.htm)) |
|  | [PressurePartId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/68b96a19-a316-81d2-b917-39a2d468894b.htm) | Gets the object id of the ProfileViewPressurePart of pressure pipe. |
|  | [PressurePartName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fb2607a6-9ee6-ec5f-cebb-4a66ec0cbda1.htm) | Gets the name of the pressure pipe. |
|  | [UseOverrideStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6f37bf64-736f-a050-7f0c-20dd913df2a5.htm) | Gets or sets whether to override style for the display of the entity.  (Inherited from [GraphOverride](GraphOverride.md)) |

## Remarks

Each PressurePipeOverride object represents an individual pressure pipe in a profile view.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
