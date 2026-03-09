Specifies the method that is used to define and draw the dimensions of the structure in model view.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbStructureStyle>]\
    Autodesk.Civil.DatabaseServices.StylesStructureStyleModelOption\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class StructureStyleModelOption : [T:Autodesk.Civil.CivilWrapper<AeccDbStructureStyle>]
```

#### VB

```
Public NotInheritable Class StructureStyleModelOption
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbStructureStyle>]
```

#### C++

```
public ref class StructureStyleModelOption sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbStructureStyle>]
```

The StructureStyleModelOption type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ModelViewOptions](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/04fead0a-fa69-0e47-d7dd-6fbfa65ee5de.htm) | Gets or sets the enum value that indicates whether the 3D object composed in the parts catalog should be used when displaying the structure in 3D. |
|  | [SimpleSolidType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f11a7350-7e6d-6288-c01d-31df9c38f528.htm) | When ModelViewOptions is defined as Simple3dPart, the 3D object composed in the parts catalog is ignored and the structure is displayed with one of the following simple shapes: cube, cylinder, or sphere. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
