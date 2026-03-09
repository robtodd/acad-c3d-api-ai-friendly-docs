The class encapsulates information about the sample data and semivariogram model required to smooth a surface using the Kriging method.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesKrigingMethodOptions\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public class KrigingMethodOptions
```

#### VB

```
Public Class KrigingMethodOptions
```

#### C++

```
public ref class KrigingMethodOptions
```

The KrigingMethodOptions type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [KrigingMethodOptions](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4ac2b4bc-b3ff-2091-3e25-8da1c52b1ab4.htm) | Initializes a new instance of the KrigingMethodOptions class |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [NuggetEffect](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9bea3273-4aed-de20-bdee-7c66654abecc.htm) | Specifies the discontinuity at the origin of the semivariogram model. |
|  | [SampleVertices](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/dafa5d99-ef3f-471b-d6e4-67653a9b762a.htm) | Specifies the TinSurfaceVertices as the sample data for the surface smoothing extrapolation. |
|  | [SemivariogramModel](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/78741bf2-baa1-9ed8-5481-a178fc828e45.htm) | Specifies the mivariogram model for smoothing a surface using the Kriging method. |
|  | [VariogramParamA](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/30ec6c68-f1a9-0252-f330-685a1ecd5ab3.htm) | Specifies the semivariogram scale factor. |
|  | [VariogramParamC](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0dfe6f48-09e2-e01d-4e12-7282753123fb.htm) | Specifies the semivariogram range factor. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
