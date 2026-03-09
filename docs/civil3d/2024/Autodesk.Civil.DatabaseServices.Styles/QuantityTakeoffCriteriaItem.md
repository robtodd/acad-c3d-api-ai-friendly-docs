Defines a material used to create quantity takeoff criteria (QuantityTakeoffCriteria).

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbQuantityTakeoffCriteria>]\
    Autodesk.Civil.DatabaseServices.StylesQuantityTakeoffCriteriaItem\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class QuantityTakeoffCriteriaItem : [T:Autodesk.Civil.CivilWrapper<AeccDbQuantityTakeoffCriteria>]
```

#### VB

```
Public NotInheritable Class QuantityTakeoffCriteriaItem
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbQuantityTakeoffCriteria>]
```

#### C++

```
public ref class QuantityTakeoffCriteriaItem sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbQuantityTakeoffCriteria>]
```

The QuantityTakeoffCriteriaItem type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a64e4729-22c5-68c6-bf52-351381433d5b.htm) | Gets the number of material items' data count. |
|  | [CutFactor](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2ece59da-e0c2-a1c8-6647-c5655509c7e0.htm) | Gets or sets the expansion or swell of the cut material. |
|  | [FillFactor](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/da38651e-43fc-4c3d-0e91-0dee3751b607.htm) | Gets or sets the contraction or shrinkage of the fill material. |
|  | [Item](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/cf5c7bba-56f1-e721-d9fa-9658eea0e50e.htm) |  |
|  | [MaterialName](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7edde890-f243-612e-cc02-e322b62b77c5.htm) | Gets or sets the material name. |
|  | [QuantityType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1bc63f0e-fdc3-ef48-7d16-812239723fec.htm) | Gets or sets the material quantity type. |
|  | [ReFillFactor](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/07856c71-4406-867c-aae0-add0fdcf8e77.htm) | Gets or sets the usability factor used to calculate how much cut material can be reused as fill. |
|  | [ShapeStyleId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/099727b0-5c5a-2cd4-3404-f2a1f5563d7b.htm) | Gets or Sets the object id of the default style used to display the material in a section view. |
|  | [ShapeStyleName](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5bc721c0-4c57-4cc5-3bf1-60cb21f45796.htm) | Gets or Sets the name of the default style used to display the material in a section view. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddCorridorShape](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/94c8d84c-d15d-453c-78fd-4e11f8c5f027.htm) | Adds a new corridor shape data with the default value to the material item. |
|  | [AddSurface](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b3d7a26c-9f70-e8b7-6c5e-fc2fa7b424e2.htm) | Remove a surface data from the material item. |
|  | [RemoveCorridorShape](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e77b81ee-d570-fade-3b9e-537db7c49c64.htm) | Remove a corridor shape data from the material item. |
|  | [RemoveSurface](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1e79c865-b19b-f0ea-7403-12c94ee453f7.htm) | Adds a new surface data with the default value to the material item. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
