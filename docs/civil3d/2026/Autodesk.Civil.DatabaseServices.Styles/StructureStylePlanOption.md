Specifies the method that is used to define and draw the dimensions of the structure in 2D plan view.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbStructureStyle>]\
    Autodesk.Civil.DatabaseServices.StylesStructureStylePlanOption\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class StructureStylePlanOption : [T:Autodesk.Civil.CivilWrapper<AeccDbStructureStyle>]
```

#### VB

```
Public NotInheritable Class StructureStylePlanOption
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbStructureStyle>]
```

#### C++

```
public ref class StructureStylePlanOption sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbStructureStyle>]
```

The StructureStylePlanOption type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [MaskConnectedObjects](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/20a79215-9f2c-51c2-a0aa-064f2fc9427c.htm) | Gets or sets the boolean value that specifies whether the pipe objects are masked by the structure object in plan view. |
|  | [PlanViewOptions](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3354acfd-8ac0-6eff-77b9-3e47aca78f25.htm) | Gets or sets the enum value that specifies whether the 2D plan view of the structure style is displayed as an outline of the 3D object, or as an AutoCAD block reference. |
|  | [Size](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ebc2471c-bc02-90e9-57dc-091b4ef5bd45.htm) | Gets or sets the absolute size of the block to display in plan view, if the SizeType is specified as aeccStructureUseAbsoluteUnits. |
|  | [SizePercent](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2bd2badf-af10-ecf6-82e0-5238de28f1da.htm) | Gets or sets the percent of screen to use when sizing the block displayed in plan view, if SizeType is defined as aeccStructureUseSizeAsPercentageOfScreen. |
|  | [SizeType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4d3e8e1b-c86d-9811-6387-51cb7d19682b.htm) | Gets or sets the enum value that controls relative sizing when an AutoCAD block is used to represent the structure in plan view. |
|  | [SymbolBlockName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7c29db5a-bc49-cad9-cb5d-0942c2a1ceff.htm) | Gets or sets the name of the block reference to use when displaying in plan view. |
|  | [SymbolBlockXScale](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0494c016-d397-adb2-4807-bbfa8e8accc2.htm) | Gets or sets the X scale to use when displaying with a block reference in plan view. |
|  | [SymbolBlockYScale](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/45556043-74ea-e40e-d07a-16d80878f7bb.htm) | Gets or sets the Y scale to use when displaying with a block reference in plan view. |
|  | [SymbolBlockZScale](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/704b5cf6-016d-d660-afb7-746459aa4049.htm) | Gets or sets the Z scale to use when displaying with a block reference in plan view. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
