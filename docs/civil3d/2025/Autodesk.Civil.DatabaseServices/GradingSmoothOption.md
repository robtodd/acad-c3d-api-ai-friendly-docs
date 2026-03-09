This class is used to save horizontal deviation, weeding distance, and arc inclusion distance options for smoothing operations.

## Inheritance Hierarchy

SystemObject\
  SystemValueType\
    Autodesk.Civil.DatabaseServicesGradingSmoothOption\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public struct GradingSmoothOption
```

#### VB

```
Public Structure GradingSmoothOption
```

#### C++

```
public value class GradingSmoothOption
```

The GradingSmoothOption type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [GradingSmoothOption](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8b68112e-cad5-210b-610d-1d31a063747b.htm) | Initializes a new instance of the GradingSmoothOption class |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ArcInclusionDistance](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c611abb7-60b6-9bc4-bf1b-4db0f3067675.htm) | Gets or sets the arc inclusion distance. |
|  | [HorizDeviation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a8667e15-1591-1f5f-5a33-aecef64fd515.htm) | Gets or sets the horizontal deviation. |
|  | [NeedSmooth](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/15522046-51e5-ec1e-266a-feee2c66a8ce.htm) | Gets or sets whether the operation needs GradingSmoothOption. |
|  | [WeedingDistance](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ae704030-5c99-cc4e-ad14-dcd4290c87fe.htm) | Gets or sets the weeding distance. |

## Remarks

These options are used as a parameter when exporting feature lines from a corridor

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
