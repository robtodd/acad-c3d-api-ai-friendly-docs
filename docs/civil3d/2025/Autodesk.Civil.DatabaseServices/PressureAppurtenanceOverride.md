Object used to change the style for an appurtenance.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbGraph>]\
    [Autodesk.Civil.DatabaseServicesGraphOverride](GraphOverride.md)\
      Autodesk.Civil.DatabaseServicesPressureAppurtenanceOverride\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccPressurePipesMgd (in AeccPressurePipesMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class PressureAppurtenanceOverride : GraphOverride
```

#### VB

```
Public NotInheritable Class PressureAppurtenanceOverride
	Inherits GraphOverride
```

#### C++

```
public ref class PressureAppurtenanceOverride sealed : public GraphOverride
```

The PressureAppurtenanceOverride type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Draw](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1ed7c3e2-b9e9-6dbc-b74a-bf018e671abd.htm) | Gets or sets whether the appurtenance will be drawn in the graph.  (Overrides [GraphOverrideDraw](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/93866e8b-48aa-c35d-a64e-dbda9a28b14b.htm)) |
|  | [OverrideStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c85288cc-dd8e-6a11-9b3a-688de3a143c0.htm) | Sets the override style of the appurtenance.  (Overrides [GraphOverrideOverrideStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/686ee7af-4fa3-5faf-5b91-9b62fb9c9554.htm)) |
|  | [OverrideStyleName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/20290644-f875-d8a2-8c6a-f7368c5d5a73.htm) | Sets the override style of the appurtenance.  (Overrides [GraphOverrideOverrideStyleName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5dafe05e-2c18-5ee0-efcd-08c27aca1260.htm)) |
|  | [PressurePartId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/eb0c9f2a-6651-be08-28b5-dfb15581dae9.htm) | Gets the object id of the ProfileViewPressurePart of appurtenance. |
|  | [PressurePartName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/fcc17f57-ba60-2f50-e69b-cfd5ba123841.htm) | Gets the name of the appurtenance. |
|  | [UseOverrideStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6f37bf64-736f-a050-7f0c-20dd913df2a5.htm) | Gets or sets whether to override style for the display of the entity.  (Inherited from [GraphOverride](GraphOverride.md)) |

## Remarks

Each PressureAppurtenanceOverride object represents an individual appurtenance in a profile view.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
