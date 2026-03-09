Base class for StructureStyleProfileOption and StructureStyleSectionOption.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbStructureStyle>]\
    Autodesk.Civil.DatabaseServices.StylesStructureStyleOptionBase\
      [Autodesk.Civil.DatabaseServices.StylesStructureStyleProfileOption](StructureStyleProfileOption.md)\
      [Autodesk.Civil.DatabaseServices.StylesStructureStyleSectionOption](StructureStyleSectionOption.md)\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public abstract class StructureStyleOptionBase : [T:Autodesk.Civil.CivilWrapper<AeccDbStructureStyle>]
```

#### VB

```
Public MustInherit Class StructureStyleOptionBase
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbStructureStyle>]
```

#### C++

```
public ref class StructureStyleOptionBase abstract : public [T:Autodesk.Civil.CivilWrapper<AeccDbStructureStyle>]
```

The StructureStyleOptionBase type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [BlockInsertLocation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ca75130a-9327-0a94-177b-f029ab80744b.htm) | Gets or sets the insertion point to use for the block displayed in profile/section view. |
|  | [MaskConnectedObjects](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/58ab5616-9f2b-fa2c-4d8f-9fd0c8471446.htm) | Gets or sets the boolean value that specifies whether the pipe objects are masked by the structure object in profile/section view. |
|  | [SizeType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4cef8912-a8b7-8a85-8307-bbdaf494c390.htm) | Gets or sets the enum value that controls relative sizing when an AutoCAD block is used to represent the structure in profile/section view. |
|  | [SymbolBlockName](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/805a80ca-0a51-9b93-3a81-7eaad4696012.htm) | Gets or sets the name of the block reference to use when displaying in profile/section view. |
|  | [SymbolBlockXScale](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/13a90746-ffc9-30c5-13f6-7bf1c84125cd.htm) | Gets or sets the x scale to use when displaying with a block reference in profile/section view. |
|  | [SymbolBlockYScale](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/bde2c42d-757f-0846-446d-c59c33f4541f.htm) | Gets or sets the y scale to use when displaying with a block reference in profile/section view. |
|  | [SymbolBlockZScale](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e9e897cc-fdce-aed5-b538-7971c861a44f.htm) | Gets or sets the z scale to use when displaying with a block reference in profile/section view. |
|  | [ViewOptions](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d0bdb01f-7b03-44c1-5db1-1233a6284e81.htm) | Gets or sets the enum value that specifies whether the 2D plan view of the structure style is displayed as an outline of the 3D object, or as an AutoCAD block reference. |
|  | [XSize](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b6633c8e-67df-4a1c-10fc-461e9b5d2b99.htm) | Gets or sets the absolute X-dimension size of the block to display in profile/section view. |
|  | [XSizePercent](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ef8b3367-aa4d-865d-336d-6e21c95119c1.htm) | Gets or sets the percentage of the screensize (X-dimension) for the block to display in profile/section view. |
|  | [YSize](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9120928c-1387-c0ca-d020-7ca5313cecaf.htm) | Gets or sets the absolute Y-dimension size of the block to display in profile/section view. |
|  | [YSizePercent](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/fc23b79f-caae-1673-16ac-2e3cd8fc8c7d.htm) | Gets or sets the percentage of the screensize (Y-dimension) for the block to display in profile/section view. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
