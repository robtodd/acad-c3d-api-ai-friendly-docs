This class represents a super-elevation critical station on an Alignment object.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesSuperelevationCriticalStation\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class SuperelevationCriticalStation : IDisposable
```

#### VB

```
Public NotInheritable Class SuperelevationCriticalStation
	Implements IDisposable
```

#### C++

```
public ref class SuperelevationCriticalStation sealed : IDisposable
```

The SuperelevationCriticalStation type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ParentAlignmentId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5f39c715-ab64-9f89-5b42-72c588220fe8.htm) | Gets the ObjectId of the parent Alignment. |
|  | [Station](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2efd6f85-613e-9b9f-1a6b-da1384aa48a1.htm) | Gets or sets the station of the SuperelevationCriticalStation object. |
|  | [StationType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/290c5152-2e93-8fcd-7fb3-480f49fcc168.htm) | Gets the critical station type of the SuperelevationCriticalStation object. |
|  | [SuperelevationCurveName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b3b391d8-58c5-29fa-87ec-0ccff543b2c6.htm) | Gets the name of the SuperelevationCurve where the critical station belongs. |
|  | [TransitionDescription](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/510085ba-dd94-a563-ea36-9d5b85ce4d91.htm) | Gets or sets a string value that describes the transition type. |
|  | [TransitionRegionType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c4555b28-5e19-fa0e-6e0f-d551bde0f255.htm) | Gets a value specifying whether the critical station is bound to the begining of the curve (In) or the end of the curve (Out). |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [BreakSegment](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f97a004a-e5da-a97c-cdca-2c037e35791e.htm) | Removes the super-elevation information from the specified segment type. |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cb566515-ddf4-800c-08c9-02cf2b4ccc0b.htm) | Releases all resources used by the SuperelevationCriticalStation |
|  | [GetSlope](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7de26688-8624-b90e-4f10-229bc97c9e4f.htm) | Returns the slope at the specified segment type. |
|  | [GetSmoothingLength](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e0185848-e673-a7cd-0e71-b9ca732a22a7.htm) | Returns the smoothing length at the specified segment type. |
|  | [IsGradeBreak](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5d422336-7451-e412-d9bf-e35cb6243c6a.htm) | Returns whether there is a slope change from previous segment and next segment. |
|  | [RemoveGradeBreak](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/038fe442-65a0-85fb-dc78-cde9bd5333a0.htm) | Resets the slope value to its initialization value at the specified segment type. |
|  | [SetSlope](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8bedbe5e-b822-65ca-5b52-1aadca637da1.htm) | Sets the slope at the specified segment type. |
|  | [SetSmoothingLength](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d47579fc-b612-ed70-97c8-a1270d4e8a7d.htm) | Sets the smoothing length at the specified segment type. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
