This class encapsulates the properties that are necessary to add an autowidening from a criteria file.
It is used by the OffsetAlignmentInfo::AddAutoWidenings() method.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesAutoWideningCriteriaInfo\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class AutoWideningCriteriaInfo
```

#### VB

```
Public Class AutoWideningCriteriaInfo
```

#### C++

```
public ref class AutoWideningCriteriaInfo
```

The AutoWideningCriteriaInfo type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [AutoWideningCriteriaInfo](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/0bb77a09-88ad-f458-203b-1f4d2a5b4ab7.htm) | Initializes a new instance of the AutoWideningCriteriaInfo class |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AttainmentMethod](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/765cd3fe-90b2-e2e0-23be-93e5afafb14c.htm) | The attainment method. |
|  | [CriteriaFileName](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2762d31b-7e5e-de0f-c27d-d4eeb9368575.htm) | The name of the criteria file. |
|  | [LaneWidth](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/189d54ee-8d02-5384-e701-9348004c1f7f.htm) | The lane width. |
|  | [LeftLanesCount](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9ebd02c9-8a78-558d-9006-46c502205d7e.htm) | The number of left lanes. |
|  | [MinimumRadiusTableName](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1694989c-e93f-1177-d6ac-9b6b4b3f102a.htm) | The name of the minimum radius table. |
|  | [RightLanesCount](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ba76b27a-7fb6-9ea2-4d1f-dd1abcc78024.htm) | The number of right lanes. |
|  | [SpiralPercentForSC](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/09aa837a-54dc-d1ee-5c5b-e65183438668.htm) | The percent spiral for spiral curves. |
|  | [TangentPercentForTC](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d8ce4a34-8c1f-6562-5774-f96e6b7040d5.htm) | The percent tangent for tangent curves. |
|  | [TransitionLengthTableName](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a4fc6435-cd47-991b-dfac-a9ec31deffcf.htm) | The name of the transition length table. |
|  | [WheelbaseLength](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/0553cd22-ef24-6850-abe0-e3ad72217be8.htm) | The wheelbase length. |
|  | [WideningMethod](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e350fc5d-b496-e8e6-4f8d-11db85149d1b.htm) | The name of the widening method. |
|  | [WideningSide](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/682708da-2972-612d-feed-11e04082f336.htm) | The side to apply the widening to. |

## Remarks

1. Users are responsible for keeping the AutoWideningCriteriaInfo in a correct status, which means all the properties in this class should be valid.
2. The CriteraFileName should keep consistent with the center line alignment's criteria file name.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
