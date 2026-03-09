The PointCloud class. This class wraps AutoCAD's AcDbPointCloud entity.
PointClouds are objects that can contain very large numbers of points.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            Entity\
              Autodesk.Civil.DatabaseServicesPointCloud\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class PointCloud : Entity
```

#### VB

```
Public NotInheritable Class PointCloud
	Inherits Entity
```

#### C++

```
public ref class PointCloud sealed : public Entity
```

## Remarks

The PointCloud managed database object will most likely be implemented
in acad at some point in the future. At that time, the Civil wrapper for
it will be removed.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
