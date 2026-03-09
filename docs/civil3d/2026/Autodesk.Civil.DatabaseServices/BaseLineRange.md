## Inheritance Hierarchy

SystemObject\
  SystemValueType\
    Autodesk.Civil.DatabaseServicesBaseLineRange\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public struct BaseLineRange
```

#### VB

```
Public Structure BaseLineRange
```

#### C++

```
public value class BaseLineRange
```

The BaseLineRange type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [BaseLineId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b46ee879-a446-04a7-9b86-02cd8168b9e3.htm) | Gets or sets the baseline ID. |
|  | [EndStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/aab9c58a-5a9d-c0b8-8ec7-440e4e19f25b.htm) | Gets or sets the end station of the baseline range. |
|  | [StartStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c98dca79-f383-13e6-4b97-27d61762ff72.htm) | Gets or sets the start station of the baseline range. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CheckStationRange](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6b8392cf-7f78-d055-0103-995b5b1d2d4c.htm) | Checks that the specified range is within the start and end station of the baseline. |

## Remarks

This class specifies a station range in a baseline that can be used to export the included corridor points
as COGO points.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
