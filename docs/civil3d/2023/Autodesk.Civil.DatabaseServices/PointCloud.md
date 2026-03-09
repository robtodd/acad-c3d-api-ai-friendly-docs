The PointCloud class. This class wraps AutoCAD's AcDbPointCloud entity.
PointClouds are objects that can contain very large numbers of points.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public sealed class PointCloud : Entity
```

#### Visual Basic

```
Public NotInheritable Class PointCloud _
	Inherits Entity
```

#### Visual C++

```
public ref class PointCloud sealed : public Entity
```

## Remarks

The PointCloud managed database object will most likely be implemented
in acad at some point in the future. At that time, the Civil wrapper for
it will be removed.

## Inheritance Hierarchy

System.Object\
  System.MarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            Entity\
              Autodesk.Civil.DatabaseServices.PointCloud\

## See Also

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
