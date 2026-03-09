Represents curve Geometry for Pipe, which is an arc in x,y plane.
The z-value of points on the curve is calculated by interpolating the z-value along the
arc based on the starting and ending points.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      Autodesk.Civil.DatabaseServicesPipeCurveGeometry\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class PipeCurveGeometry : DisposableWrapper
```

#### VB

```
Public Class PipeCurveGeometry
	Inherits DisposableWrapper
```

#### C++

```
public ref class PipeCurveGeometry : public DisposableWrapper
```

The PipeCurveGeometry type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [PipeCurveGeometry(Point3d, Point2d, Point3d)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/75a6c21b-f068-215e-2fc9-10db21f247c2.htm) | Creates PipeCurveGeometry by start point, second point, and end Point. |
|  | [PipeCurveGeometry(Point3d, Point3d, Vector2d)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/31af2e7d-fc18-ed70-0ad8-eca75689dcf1.htm) | Creates PipeCurveGeometry by start point, end Point, and direction of tangent on end point. |
|  | [PipeCurveGeometry(Point3d, Point3d, Double)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/02659481-fb49-d65c-5d22-4395c9a1b8f5.htm) | Creates PipeCurveGeometry by start point, end Point, and bulge. |
|  | [PipeCurveGeometry(Point3d, Vector2d, Point3d)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/67cec498-b5bb-7271-0c40-fc8a48c2eef5.htm) | Creates PipeCurveGeometry by start point, direction of tangent on start point, and end Point. |
|  | [PipeCurveGeometry(Point3d, Point2d, Point3d, Boolean)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/bbf8ec76-3add-ce5e-a129-d9cf0ecd763b.htm) | Creates PipeCurveGeometry by start point, second point, center point of arc, end Point, and isClockwise flag. |
|  | [PipeCurveGeometry(Point3d, Point3d, Double, Boolean, Boolean)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ea24f7fc-3168-4de9-279c-7819d52e168e.htm) | Creates PipeCurveGeometry by start point, end Point, radius, isClockwise and isGreaterThan180 flags. |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Bulge](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/eff35731-e69c-e88e-9eed-5963b00a5ff4.htm) | Gets the bulge value of the arc on x,y plane. |
|  | [EndPoint](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/212b9a0b-c1a5-bbc7-32a3-cb0e4eb8c218.htm) | Gets the end point. |
|  | [StartPoint](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/45ea488a-6e30-e545-6c59-6151b8c9b32e.htm) | Gets the start point. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetArc2d](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d5f62f37-4fbe-f8ad-a536-6ddd76b12bc2.htm) | Gets the arc geometry on x,y plane. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
