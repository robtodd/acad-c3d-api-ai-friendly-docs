Angle property template.

**Namespace:** [Autodesk.Civil](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public class PropertyAngle : PropertyDouble
```

#### Visual Basic

```
Public Class PropertyAngle _
	Inherits PropertyDouble
```

#### Visual C++

```
public ref class PropertyAngle : public PropertyDouble
```

## Remarks

The angle value will be converted to a value automatically that is fall in the range [0, 2\*PI).

## Inheritance Hierarchy

System.Object\
  System.MarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        [Autodesk.Civil.Property<double,double,Autodesk::Civil::CastOp<double,double> >](Property_double_double_Autodesk.Civil.CastOp_double_double.md)\
          [Autodesk.Civil.PropertyDouble](PropertyDouble.md)\
            Autodesk.Civil.PropertyAngle\

## See Also

[PropertyAngle Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/d15ced7d-abb4-8500-0827-371337718747.htm)

[Autodesk.Civil Namespace](_index.md)
