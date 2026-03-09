Angle property template.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        [Autodesk.CivilProperty<double,double,Autodesk::Civil::CastOp<double,double> >](Property_double_double_Autodesk.Civil.CastOp_double_double.md)\
          [Autodesk.CivilPropertyDouble](PropertyDouble.md)\
            Autodesk.CivilPropertyAngle\
\
\
**Namespace:** [Autodesk.Civil](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class PropertyAngle : PropertyDouble
```

#### VB

```
Public Class PropertyAngle
	Inherits PropertyDouble
```

#### C++

```
public ref class PropertyAngle : public PropertyDouble
```

The PropertyAngle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [IsOverridable](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ecc9595e-bdc7-4f63-756a-c5c21f3d4b44.htm) | (Inherited from [Property<double,double,Autodesk::Civil::CastOp<double,double> >](Property_double_double_Autodesk.Civil.CastOp_double_double.md)) |
|  | [Locked](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9536e9b8-4b26-7b18-9885-b1824824c5a1.htm) | (Inherited from [Property<double,double,Autodesk::Civil::CastOp<double,double> >](Property_double_double_Autodesk.Civil.CastOp_double_double.md)) |
|  | [Overridden](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/265b2645-b76b-2259-142f-bf2fa30a5bd3.htm) | (Inherited from [Property<double,double,Autodesk::Civil::CastOp<double,double> >](Property_double_double_Autodesk.Civil.CastOp_double_double.md)) |
|  | [Value](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a366ebb2-cce7-f3f8-311c-a059447f14c5.htm) | (Overrides [Property<double,double,Autodesk::Civil::CastOp<double,double> >Value](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/efa679c8-01a2-eaeb-c941-ddc76975a625.htm)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [InternalGetValue](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1190030f-7cf4-5b47-81b3-c55f63f189ea.htm) | (Inherited from [Property<double,double,Autodesk::Civil::CastOp<double,double> >](Property_double_double_Autodesk.Civil.CastOp_double_double.md)) |
|  | [InternalSetValue](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/909df4a7-2a12-8471-e65f-48fd4bd97ec4.htm) | (Inherited from [Property<double,double,Autodesk::Civil::CastOp<double,double> >](Property_double_double_Autodesk.Civil.CastOp_double_double.md)) |

## Remarks

The angle value will be converted to a value automatically that is fall in the range [0, 2\*PI).

## See Also

#### Reference

[Autodesk.Civil Namespace](_index.md)
