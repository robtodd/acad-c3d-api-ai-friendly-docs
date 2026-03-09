The base class for all label classes, including single-feature labels (FeatureLabel derived classes) and group labels (LabelGroup derived classes). This class implements the ICommonLabelOptions interface, which defines common label behaviors.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public abstract class LabelBase : Entity,
	ICommonLabelOptions
```

#### Visual Basic

```
Public MustInherit Class LabelBase _
	Inherits Entity _
	Implements ICommonLabelOptions
```

#### Visual C++

```
public ref class LabelBase abstract : public Entity,
	ICommonLabelOptions
```

## Inheritance Hierarchy

System.Object\
  System.MarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            Entity\
              Curve\
                Entity\
                  [Autodesk.Civil.DatabaseServices.Entity](Entity.md)\
                    Autodesk.Civil.DatabaseServices.LabelBase\
                      [Autodesk.Civil.DatabaseServices.Label](Label.md)\
                      [Autodesk.Civil.DatabaseServices.LabelGroup](LabelGroup.md)\

## See Also

[LabelBase Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/ce1f6bd4-8578-6b0c-a9bb-69d41566cf81.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
