This class encapsulates the properties and operations of an offset alignment object.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]\
    Autodesk.Civil.DatabaseServicesOffsetAlignmentInfo\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class OffsetAlignmentInfo : [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]
```

#### VB

```
Public Class OffsetAlignmentInfo
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]
```

#### C++

```
public ref class OffsetAlignmentInfo : public [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]
```

The OffsetAlignmentInfo type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [LockMode](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/52cc1fa4-9891-d091-62b2-1100866a9730.htm) | Gets or sets the lock mode of the Offset Alignment. |
|  | [LockToEndStation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f861accc-ecbc-8428-69cb-7f815f97b6cc.htm) | Gets or sets a boolean value indicates that whether locks the Offset Alignment to the end station of the parent alignment. |
|  | [LockToStartStation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1d31abf4-a81c-7dfc-397f-0b6d4b43c4b7.htm) | Gets or sets a boolean value indicates that whether locks the Offset Alignment to the start station of the parent alignment. |
|  | [NominalOffset](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/8e09ce7d-edbd-16d4-7659-0c23ba1ccfed.htm) | Sets or gets the nominal offset for the Offset Alignment. |
|  | [ParentAlignmentId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/37aa8fc5-cb66-c4b4-4052-cc6f932b1117.htm) | Gets the ObjectId of the parent alignment. |
|  | [Regions](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b9945e36-adb9-15c5-0bda-0b7e32b81497.htm) | Gets a collection of the existing AlignmentRegion objects in the Alignment. |
|  | [Side](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/53646aeb-4e5d-a74e-d461-a382ff8207d1.htm) | Gets the side of the offset alignment relative to its parent alignment. |
|  | [Transitions](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/890af154-e1cf-2a9b-e679-64012f798b28.htm) | Gets a collection of the existing AlignmentTransition objects on the Alignment. |
|  | [UpdateMode](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/bb0585b8-3270-185a-71f4-15dacd0694b0.htm) | Gets or sets the update mode in relationship to the parent Alignment. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddAutoWidenings(AutoWideningCriteriaInfo, AlignmentSubEntityArc)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/66ed8b35-2f19-dfb7-186d-9c38665496aa.htm) | Adds automatic widenings using criteria on the specified specified curve groups of parent Alignment. |
|  | [AddAutoWidenings(AutoWideningCriteriaInfo, SweptCurveLocation)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/968db9dc-66f3-abb3-08cd-923bf0221f18.htm) | Adds automatic widenings using criteria on the specified specified location of Offset Alignment. |
|  | [AddAutoWidenings(AutoWideningInfo, AlignmentSubEntityArc)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/aa6b56be-1096-0b80-3c06-5ff0c086d82c.htm) | Adds automatic widenings using manual windening properties on the specified curve groups of the parent Alignment. |
|  | [AddAutoWidenings(AutoWideningInfo, SweptCurveLocation)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/8c8ba388-fc07-f359-7169-435ce372bd71.htm) | Adds automatic widenings using manual windening properties on the specified location of the Offset Alignment. |
|  | [AddWidening](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d1c75273-66f4-aa93-42f3-1b66d63fd31c.htm) | Adds a widening with two 0-length linear transitions to the Offset Alignment. |

## Remarks

OffsetAlignmentInfo object would be invalid if the parent alignment is deleted.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
