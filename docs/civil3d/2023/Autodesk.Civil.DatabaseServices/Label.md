The base class for all single-entity label objects.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public class Label : LabelBase, ICommonLabel
```

#### Visual Basic

```
Public Class Label _
	Inherits LabelBase _
	Implements ICommonLabel
```

#### Visual C++

```
public ref class Label : public LabelBase,
	ICommonLabel
```

## Remarks

For more information about Civil 3D labels, see the "Labels and Tags" section
of the Autodesk Civil 3D User's Guide.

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
                    [Autodesk.Civil.DatabaseServices.LabelBase](LabelBase.md)\
                      Autodesk.Civil.DatabaseServices.Label\
                        [Autodesk.Civil.DatabaseServices.FeatureLabel](FeatureLabel.md)\
                        [Autodesk.Civil.DatabaseServices.GeneralSegmentLabel](GeneralSegmentLabel.md)\
                        [Autodesk.Civil.DatabaseServices.NoteLabel](NoteLabel.md)\

## See Also

[Label Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/ead86fc7-04bf-47eb-5ed0-7161711d47d5.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
