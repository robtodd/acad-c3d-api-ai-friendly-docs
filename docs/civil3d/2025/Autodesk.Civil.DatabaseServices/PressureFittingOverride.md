Object used to change the style for a fitting.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbGraph>]\
    [Autodesk.Civil.DatabaseServicesGraphOverride](GraphOverride.md)\
      Autodesk.Civil.DatabaseServicesPressureFittingOverride\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccPressurePipesMgd (in AeccPressurePipesMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class PressureFittingOverride : GraphOverride
```

#### VB

```
Public NotInheritable Class PressureFittingOverride
	Inherits GraphOverride
```

#### C++

```
public ref class PressureFittingOverride sealed : public GraphOverride
```

The PressureFittingOverride type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Draw](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/50c5d222-cb12-bfa7-f792-f16decdfb1d3.htm) | Gets or sets whether the fitting will be drawn in the graph.  (Overrides [GraphOverrideDraw](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/93866e8b-48aa-c35d-a64e-dbda9a28b14b.htm)) |
|  | [OverrideStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e87831b1-3bd7-4d47-d662-cd2af36f4483.htm) | Sets the override style of the fitting.  (Overrides [GraphOverrideOverrideStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/686ee7af-4fa3-5faf-5b91-9b62fb9c9554.htm)) |
|  | [OverrideStyleName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f6a60beb-3bcf-1178-3606-9be5737f254a.htm) | Sets the override style of the fitting.  (Overrides [GraphOverrideOverrideStyleName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5dafe05e-2c18-5ee0-efcd-08c27aca1260.htm)) |
|  | [PressurePartId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/eb69d3a7-d0e4-d3f8-df9e-4c904362a946.htm) | Gets the object id of the ProfileViewPressurePart of fitting. |
|  | [PressurePartName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1b586824-e67d-6603-ec1b-7147ad7ae00f.htm) | Gets the name of the fitting. |
|  | [UseOverrideStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6f37bf64-736f-a050-7f0c-20dd913df2a5.htm) | Gets or sets whether to override style for the display of the entity.  (Inherited from [GraphOverride](GraphOverride.md)) |

## Remarks

Each PressureFittingOverride object represents an individual fitting in a profile view.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
