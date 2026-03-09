Defines a line used in a SlopePatternComponent.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbSlopePatternStyle>]\
    Autodesk.Civil.DatabaseServices.StylesSlopePatternLine\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class SlopePatternLine : [T:Autodesk.Civil.CivilWrapper<AeccDbSlopePatternStyle>]
```

#### VB

```
Public NotInheritable Class SlopePatternLine
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbSlopePatternStyle>]
```

#### C++

```
public ref class SlopePatternLine sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbSlopePatternStyle>]
```

The SlopePatternLine type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Color](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/91667793-0b55-6260-ab8e-85ad72ddd493.htm) | Specifies the color of the line. |
|  | [Grade1](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/bfc9bf8b-c012-880d-c596-e18e09322e77.htm) | Specifies the first grade values for the component. |
|  | [Grade2](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/93bed275-5889-14b3-1edd-78adeee1bd19.htm) | Specifies the second grade values for the component. |
|  | [Length](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2558dc6b-a5ee-4f83-2c11-67a995c6e21a.htm) | Specifies the length value in drawing units (usually feet or meters). The line is trimmed if the slope is shorter than this length. |
|  | [LengthType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c368013b-186b-50f9-c529-fa2e9909a946.htm) | Specifies how to determine the line length for this component. |
|  | [Linetype](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2cb55be3-1866-8d03-9e8e-00a757a1b55b.htm) | Specifies the linetype for the component. |
|  | [LineWeight](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7dd07a93-2634-7b1c-111d-ac55bd44cc6a.htm) | Specifies the lineweight for the component. |
|  | [MaximumLength](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1db04997-57e0-08c5-36f0-941fd8c56ed9.htm) | Specifies the maximum line length in drawing units. |
|  | [PercentofLength](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/61aa377b-cfe5-96e2-2f28-74b836c78a50.htm) | Specifies the percentage value up to a specified maximum. |
|  | [PercentofLength1](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/82a32b91-fbc0-f816-a14d-a56bb03a8532.htm) | Specifies the line length as a percent of slope length for Slope 1. |
|  | [PercentofLength2](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/cce0f93d-abe3-e0a7-f99f-f853b037245e.htm) | Specifies the line length as a percent of slope length for Slope 2. |
|  | [StartType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/16533daa-1c0d-24ed-fb44-11c939694ec6.htm) | Specifies whether the pattern begins at the top or bottom of the slope. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
