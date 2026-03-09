Base interface for settings that define the appearance of the pipe in a 2D plan view. Used by PipeStylePlanOption and PipeStyleProfileOption.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbPipeStyle>]\
    Autodesk.Civil.DatabaseServices.StylesPipeStyleOptionBase\
      [Autodesk.Civil.DatabaseServices.StylesPipeStylePlanOption](PipeStylePlanOption.md)\
      [Autodesk.Civil.DatabaseServices.StylesPipeStyleProfileOption](PipeStyleProfileOption.md)\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public abstract class PipeStyleOptionBase : [T:Autodesk.Civil.CivilWrapper<AeccDbPipeStyle>]
```

#### VB

```
Public MustInherit Class PipeStyleOptionBase
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbPipeStyle>]
```

#### C++

```
public ref class PipeStyleOptionBase abstract : public [T:Autodesk.Civil.CivilWrapper<AeccDbPipeStyle>]
```

The PipeStyleOptionBase type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AlignHatchToPipe](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/dbf303a5-d05d-cb43-5ba2-5edbfa50ef83.htm) | Gets or sets the AlignHatchToPipe value that specifies whether the angle of the hatch lines for the pipe align with the angle of the pipe. |
|  | [EndLineSize](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2f190bbb-7eb1-dafc-196a-fc1074b3802a.htm) | Pipe style end line size. |
|  | [EndLineSizePercent](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7fab7122-7cb2-fe56-e179-a15733dbfc62.htm) | Pipe style end line size percent. |
|  | [EndSizeOptions](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/47892807-5617-ff71-a158-adf953139db6.htm) | Gets or sets the PipeDisplayOptions value that specifies whether pipe end size is drawn in absolute units, to drawing scale, or as a percentage of the screen size. |
|  | [EndSizeType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f59b8488-e34a-73be-ebef-6884cb92be8d.htm) | Specifies the appearance of the pipe end, such as draw to inner wall, draw to outer wall, or user-defined. |
|  | [HatchOptions](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/87c5ad3a-dbe8-aa68-78bd-63bff45d0115.htm) | Specifies which components of the pipe shape display a hatch pattern. |
|  | [InnerDiameter](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4f3d5e82-e893-7647-647c-519ede34b2b4.htm) | Specifies the inner pipe wall dimensions as an absolute value. |
|  | [InnerDiameterPercent](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/226ddc29-4d6c-b3f7-1805-93da93963ab4.htm) | Specifies the inner pipe wall dimensions as a percent of drawing size. |
|  | [OuterDiameter](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/96ac3d72-ca95-b885-52f9-dea88ff967f4.htm) | Specifies the outer pipe wall dimensions as an absolute value. |
|  | [OuterDiameterPercent](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/36551035-6a2f-046f-0806-3d47b01c7212.htm) | Specifies the outer pipe wall dimensions as a percent of drawing size. |
|  | [PipeToPipeEndCleanup](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/08d0ddd2-4120-b0bc-45cd-08435f12565b.htm) | Gets or sets the PipeToPipeEndCleanup value that specifies whether the appearance of pipe to pipe connections in plan/profile view is cleaned up. |
|  | [WallSizeOptions](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/dea9b670-d0df-140e-0c47-050e3812c06f.htm) | Gets or sets the PipeDisplayOptions value that specifies whether pipe wall size is drawn in absolute units, to drawing scale, or as a percentage of the screen size. |
|  | [WallSizeType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/19e66bd8-fce5-a3bf-f50f-c83f869bdfb9.htm) | Specifies the method that will be used to define and draw the dimensions of the pipe wall. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
