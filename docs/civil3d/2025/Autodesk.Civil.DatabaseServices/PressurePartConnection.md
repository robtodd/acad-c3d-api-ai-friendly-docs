A pressure pipe network part, base class for PressurePipe, PressureFitting and PressureAppurtenance classes.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      Autodesk.Civil.DatabaseServicesPressurePartConnection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccPressurePipesMgd (in AeccPressurePipesMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public class PressurePartConnection : DisposableWrapper
```

#### VB

```
Public Class PressurePartConnection
	Inherits DisposableWrapper
```

#### C++

```
public ref class PressurePartConnection : public DisposableWrapper
```

The PressurePartConnection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ConnectedId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3a1e05eb-5f28-f34b-8f15-70b20db3c873.htm) | Gets the ObjectId of the connected object |
|  | [ConnectedIndex](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/889ab875-547a-00a4-0420-8a7516d5c477.htm) | Gets the connected object's port index |
|  | [Deflection](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/dd3f0f78-3b8a-4901-57b2-9f8155bb21c8.htm) | Gets the deflection s of the network part connection. |
|  | [DeflectionUnit](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/56f05b96-76a3-1721-0531-55f16619f038.htm) | Gets the units of the deflection of the network part connection. |
|  | [Direction](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a5ee081c-db30-d8a0-7baf-030d798349ac.htm) | Gets the direction of the network part connection. |
|  | [EngagementLength](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b6a68731-5f5d-4e5f-2927-cb93a4914d2e.htm) | Gets the direction of the network part connection. |
|  | [EngagementLengthUnit](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c1de6bea-8588-0fc7-c11e-64dd356910e6.htm) | Gets the units of the engagement length |
|  | [JointEndType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1b16135f-6690-d087-a774-84024158bf62.htm) | Gets the joint end type of the network part connection. |
|  | [NominalDiameter](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9eacb21b-2c80-5feb-128d-733572096c4d.htm) | Gets the nominal of the network part connection. |
|  | [NominalDiameterUnit](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5e4689e9-6b72-9f2a-fc0d-e5a783ae6a6d.htm) | Gets the units of the nominal of the network part connection. |
|  | [Open](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d927199a-0f8b-4c4a-3cd9-2cb6ece80984.htm) | Returns true of the connection is open, false if it is closed. |
|  | [OutsideDiameter](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/bc3c3671-b860-0a67-fbd7-9b7e8815ddf4.htm) | Gets the outside nominal diameter of the network part connection. |
|  | [OutsideDiameterUnit](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/687d4067-d117-4ff2-7306-3772ec3cbadb.htm) | Gets the units of the outside diameter of the network part connection. |
|  | [Position](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/954afebf-723b-edf7-35a7-3a10f6386a2b.htm) | Gets the position of the network part connection. |
|  | [WallThickness](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b02738a8-7d94-4f50-ed47-e3b85598694e.htm) | Gets the wall thickness of the network part connection. |
|  | [WallThicknessUnit](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9bc4cf26-967c-b02e-98a7-353d49474b68.htm) | Gets the units of the wall thickness of the network part connection. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [DeleteUnmanagedObject](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/825e9757-7853-ee9d-2614-df72fa42d8d4.htm) | (Overrides DisposableWrapper.DeleteUnmanagedObject) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
