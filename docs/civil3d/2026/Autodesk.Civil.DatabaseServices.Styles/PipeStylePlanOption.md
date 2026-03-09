Settings that define the appearance of the pipe in a 2D plan view.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbPipeStyle>]\
    [Autodesk.Civil.DatabaseServices.StylesPipeStyleOptionBase](PipeStyleOptionBase.md)\
      Autodesk.Civil.DatabaseServices.StylesPipeStylePlanOption\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class PipeStylePlanOption : PipeStyleOptionBase
```

#### VB

```
Public NotInheritable Class PipeStylePlanOption
	Inherits PipeStyleOptionBase
```

#### C++

```
public ref class PipeStylePlanOption sealed : public PipeStyleOptionBase
```

The PipeStylePlanOption type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AlignHatchToPipe](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/dbf303a5-d05d-cb43-5ba2-5edbfa50ef83.htm) | Gets or sets the AlignHatchToPipe value that specifies whether the angle of the hatch lines for the pipe align with the angle of the pipe.  (Inherited from [PipeStyleOptionBase](PipeStyleOptionBase.md)) |
|  | [CenterlineOptions](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7526dc36-3588-255e-435d-fc0e0638506b.htm) | Gets or sets the method that will be used to define and draw the dimensions of the pipe centerline. |
|  | [CenterlineSize](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d24a6f33-757b-35e2-b79e-cab355e48fa3.htm) | Gets or sets pipe style center line size. |
|  | [CenterlineSizePercent](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bcd975f3-8d08-fee6-df0d-f143d4f440df.htm) | Gets or sets pipe style center line size percent. |
|  | [CenterlineWidthOptions](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2855a47c-8a1a-0526-7048-75739f412dd5.htm) | Gets or sets the center line width option. |
|  | [EndLineSize](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2f190bbb-7eb1-dafc-196a-fc1074b3802a.htm) | Pipe style end line size.  (Inherited from [PipeStyleOptionBase](PipeStyleOptionBase.md)) |
|  | [EndLineSizePercent](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7fab7122-7cb2-fe56-e179-a15733dbfc62.htm) | Pipe style end line size percent.  (Inherited from [PipeStyleOptionBase](PipeStyleOptionBase.md)) |
|  | [EndSizeOptions](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/47892807-5617-ff71-a158-adf953139db6.htm) | Gets or sets the PipeDisplayOptions value that specifies whether pipe end size is drawn in absolute units, to drawing scale, or as a percentage of the screen size.  (Inherited from [PipeStyleOptionBase](PipeStyleOptionBase.md)) |
|  | [EndSizeType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f59b8488-e34a-73be-ebef-6884cb92be8d.htm) | Specifies the appearance of the pipe end, such as draw to inner wall, draw to outer wall, or user-defined.  (Inherited from [PipeStyleOptionBase](PipeStyleOptionBase.md)) |
|  | [HatchOptions](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/87c5ad3a-dbe8-aa68-78bd-63bff45d0115.htm) | Specifies which components of the pipe shape display a hatch pattern.  (Inherited from [PipeStyleOptionBase](PipeStyleOptionBase.md)) |
|  | [InnerDiameter](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4f3d5e82-e893-7647-647c-519ede34b2b4.htm) | Specifies the inner pipe wall dimensions as an absolute value.  (Inherited from [PipeStyleOptionBase](PipeStyleOptionBase.md)) |
|  | [InnerDiameterPercent](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/226ddc29-4d6c-b3f7-1805-93da93963ab4.htm) | Specifies the inner pipe wall dimensions as a percent of drawing size.  (Inherited from [PipeStyleOptionBase](PipeStyleOptionBase.md)) |
|  | [OuterDiameter](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/96ac3d72-ca95-b885-52f9-dea88ff967f4.htm) | Specifies the outer pipe wall dimensions as an absolute value.  (Inherited from [PipeStyleOptionBase](PipeStyleOptionBase.md)) |
|  | [OuterDiameterPercent](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/36551035-6a2f-046f-0806-3d47b01c7212.htm) | Specifies the outer pipe wall dimensions as a percent of drawing size.  (Inherited from [PipeStyleOptionBase](PipeStyleOptionBase.md)) |
|  | [PipeToPipeEndCleanup](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/08d0ddd2-4120-b0bc-45cd-08435f12565b.htm) | Gets or sets the PipeToPipeEndCleanup value that specifies whether the appearance of pipe to pipe connections in plan/profile view is cleaned up.  (Inherited from [PipeStyleOptionBase](PipeStyleOptionBase.md)) |
|  | [WallSizeOptions](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/dea9b670-d0df-140e-0c47-050e3812c06f.htm) | Gets or sets the PipeDisplayOptions value that specifies whether pipe wall size is drawn in absolute units, to drawing scale, or as a percentage of the screen size.  (Inherited from [PipeStyleOptionBase](PipeStyleOptionBase.md)) |
|  | [WallSizeType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/19e66bd8-fce5-a3bf-f50f-c83f869bdfb9.htm) | Specifies the method that will be used to define and draw the dimensions of the pipe wall.  (Inherited from [PipeStyleOptionBase](PipeStyleOptionBase.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
