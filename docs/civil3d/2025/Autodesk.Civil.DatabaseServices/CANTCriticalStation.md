This class represents a CANT critical station on an Alignment object.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesCANTCriticalStation\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class CANTCriticalStation : IDisposable
```

#### VB

```
Public NotInheritable Class CANTCriticalStation
	Implements IDisposable
```

#### C++

```
public ref class CANTCriticalStation sealed : IDisposable
```

The CANTCriticalStation type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AppliedCANT](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a5f3a3c0-941e-a2bb-94f7-a599104c8e70.htm) | Returns the slope at the specified segment type. |
|  | [CANTCurveName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5a39366a-fc69-d378-00ab-7a750b528455.htm) | Gets the name of the CANTCurve where the critical station belongs. |
|  | [CantDeficiency](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6ef20096-7b10-94ee-56f5-2ba8d01c957a.htm) | Gets the cant deficiency of the CANTCriticalStation object. |
|  | [CantDeficiencyGradient](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c7969f9d-e7bb-80a7-12ed-cce657e8e6b7.htm) | Gets the cant deficiency gradient at this cant critical station. |
|  | [CantDeficiencyVerticalSpeed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/03a01f96-d578-fe56-2d77-2e4556c83f37.htm) | Gets the cant deficiency vertical speed (km/h or mph) at this cant critical station. |
|  | [CantGradient](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/47378418-485b-694c-eb94-3f4c3c59a526.htm) | Gets the cant gradient of the CANTCriticalStation object. |
|  | [CantJerk](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a21e2c97-bec6-2b90-3a62-06bb83c027f3.htm) | Gets the cant jerk value measured for this and the previous cant critical station. |
|  | [CantRatio](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b06fa5bb-cd51-9149-4cc1-c4e41f08c960.htm) | Gets the ratio of cant deficiency to applied cant at this cant critical station. |
|  | [CurveRadius](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6059cfd4-343d-6e52-9692-5afca9c191bf.htm) | Gets the curve radius at this cant critical station. |
|  | [DesignSpeed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ccce2344-10cc-391c-245b-742f43c3105a.htm) | Gets the design speed at this cant critical station of a curve group. |
|  | [EquilibriumCant](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5c2711b5-fc3a-1ac7-87da-fc9e1fa00e1b.htm) | Gets the equilibrium cant of the CANTCriticalStation object. |
|  | [EquilibriumCantGradient](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d1bb339d-c1d1-3d1e-d350-c87ecb9b28c2.htm) | Gets the equilibrium cant gradient at this cant critical station. |
|  | [EquilibriumCantVerticalSpeed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/873c3429-59b9-2d32-0cf8-9c0a15e58abd.htm) | Gets the equilibrium cant vertical speed (km/h or mph) at this cant critical station. |
|  | [LateralAcceleration](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/98565009-8d21-e9d8-8247-58fd55b0b14a.htm) | Gets the lateral acceleration of the CANTCriticalStation object. |
|  | [LeftRailElevationDifference](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/17b83146-cf29-21c6-cb79-047ed3ade91a.htm) |  |
|  | [ParentAlignmentId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e3428543-fa6d-09c4-31a0-1f1b56be8046.htm) | Gets the ObjectId of the parent Alignment. |
|  | [RightRailElevationDifference](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/95d9ce62-a88a-9787-f06b-f4715fc3e444.htm) |  |
|  | [Station](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4b9e8e7a-0b79-ba42-0f83-012e0e60ea68.htm) | Gets or sets the station of the CANTCriticalStation object. |
|  | [StationType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6150d052-0273-91e9-94b8-1bb20e698819.htm) | Gets the critical station type of the CANTCriticalStation object. |
|  | [TransitionDescription](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/68fc522f-5368-90d5-cd5f-9e73076112e6.htm) | Gets or sets a string value that describes the transition type. |
|  | [TransitionRegionType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/75c89591-9938-a56f-e59e-4642b36c4ece.htm) | Gets a value specifying whether the critical station is bound to the begining of the curve (In) or the end of the curve (Out). |
|  | [VerticalSpeed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8425f199-6776-48c7-0912-585199333db3.htm) | Gets the vertical speed (km/h or mph) of the CANTCriticalStation object. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c86532fb-cbb2-bf61-d755-5158dd66edb9.htm) | Releases all resources used by the CANTCriticalStation |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
