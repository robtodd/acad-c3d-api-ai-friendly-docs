This class encapsulates the parameters that are necessary to create a connected alignment.
It is used by the Alignment::CreateConnectedAlignment() method.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesConnectedAlignmentParams\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public class ConnectedAlignmentParams
```

#### VB

```
Public Class ConnectedAlignmentParams
```

#### C++

```
public ref class ConnectedAlignmentParams
```

The ConnectedAlignmentParams type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [ConnectedAlignmentParams](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/71e50f34-7ed7-7776-c0a3-6d9d8ba6593e.htm) | Initializes a new instance of the ConnectedAlignmentParams class |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ArcInLength](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1dd11506-b5b6-c0e9-c59e-12ada5bcfb43.htm) | The length of the incoming Arc. |
|  | [ArcInRadius](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0f41cb76-39d8-ad51-a874-8beb86804132.htm) | The radius of the incoming Arc. |
|  | [ArcMiddleRadius](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d364df25-32fc-7330-5844-55cdc04be450.htm) | The radius of the middle Arc. |
|  | [ArcOutLength](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3c2f884b-1913-7cca-70f5-637c1358a37d.htm) | The length of the outgoing Arc. |
|  | [ArcOutRadius](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a823d398-6936-6f82-718e-c88081b6c0c1.htm) | The radius of the outgoing Arc. |
|  | [ConnectionOverlapLengthIn](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2db5899b-4a15-9fb1-03bc-5884acefca36.htm) |  |
|  | [ConnectionOverlapLengthOut](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f43382d3-d0a6-784a-bb2c-3583001b890f.htm) |  |
|  | [CurveGroupType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/938e2a1d-9036-692e-7d8d-8f4dc590c230.htm) | The curve group type of the connected Alignment. |
|  | [CurveRadius](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5cdfd7e8-8e3d-c40e-b24c-4ebb9d871942.htm) | The curve radius of the Arc. |
|  | [GreaterThan180](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/86efe6e9-b88d-6c1c-e06a-0fb701acafad.htm) | The curve group is greater than 180 or less than 180. |
|  | [IncomingParentAlignmentId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7be1b72a-648c-b7bc-3ae0-d5dce27ae9a4.htm) | The ObjectId of the incoming parent alignment. |
|  | [IncomingParentAlignmentStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/553ccffb-9043-a393-4da3-0992597661e9.htm) | The station on incoming parent alignment. It is approximate station to identify the position to intersection point of parent alignments. |
|  | [OffsetIn](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/87fe0a1d-eee2-0f16-eae0-cad2b09f42d5.htm) |  |
|  | [OffsetOut](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/07a1c5d4-471f-da16-85c8-08feb8b00b38.htm) |  |
|  | [OutgoingParentAlignmentId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b72c3fb9-716a-c8d9-0627-ceb4287366d3.htm) |  |
|  | [OutgoingParentAlignmentStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1d8a13e4-2f72-a115-86ca-7986d4ea83cb.htm) | The station on outgoing parent alignment. It is approximate station to identify the position to intersection point of parent alignments. |
|  | [ReverseSpiralInLength](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7fae22e4-fec7-38e6-e98a-857a1ae61596.htm) | The spiral in length of the spiral before Arc with the reverse direction. It's for SSCS or SSCSS |
|  | [ReverseSpiralOutLength](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5d996ae0-c5de-8048-d6d5-850ea7a10c2e.htm) | The spiral in length of the spiral after Arc with the reverse direction. It's for SCSS and SSCSS. |
|  | [SpiralDefinition](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0038f9b6-ad63-7b7b-be72-4b818df8108b.htm) | The spiral type. |
|  | [SpiralInLength](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1c0d6a9d-fa01-8094-e01e-f28e8ebac904.htm) | The spiral in length of the spiral before Arc with the same direction. |
|  | [SpiralOutLength](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f436fbe3-7433-8acc-8a8c-7aaee2ab1b8f.htm) | The spiral out length of the spiral after Arc with the same direction. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
